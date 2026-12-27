"""Run the contract review program in chapter 8.6 (both editions) without calling the API."""

import asyncio
import contextlib
import io
import re
import sys
import tempfile
import types
import unittest
from pathlib import Path
from unittest.mock import AsyncMock, patch

from claude_agent_sdk import ProcessError, ResultMessage


ROOT = Path(__file__).resolve().parents[1]
LANGUAGES = ("", "en")


def load_chapter(language):
    path = ROOT / language / "08_agent/8.6_agent_sdk_deep_dive.md"
    blocks = re.findall(r"^```python\n(.*?)^```$", path.read_text(encoding="utf-8"), re.M | re.S)
    module = types.ModuleType("contract_review")
    with patch.dict(sys.modules, {"contract_review": module}):
        exec(compile("\n\n".join(blocks), str(path), "exec"), module.__dict__)
    return module


def result(**fields):
    return ResultMessage(**{
        "subtype": "success", "duration_ms": 1, "duration_api_ms": 1, "is_error": False,
        "num_turns": 1, "session_id": "s", "stop_reason": "end_turn", "total_cost_usd": 0.1, **fields,
    })


def fake_query(replies, calls):
    """Mimic one-shot query(): yield each run's result, then raise if it is an error."""

    async def query(*, prompt, options):
        reply = replies[min(len(calls), len(replies) - 1)]
        calls.append(prompt)
        await asyncio.sleep(0)  # Let concurrent workers reach the same cache miss.
        if reply is not None:
            yield reply
            if reply.is_error:
                raise ProcessError("Claude Code returned an error result")

    return query


def risks(*quotes, level="low"):
    found = [{"clause": "1", "level": level, "reason": "r", "quote": quote} for quote in quotes]
    return result(stop_reason="tool_use", structured_output={"risks": found})


def api_error(status):
    return result(is_error=True, stop_reason="stop_sequence", api_error_status=status)


class ContractReviewTests(unittest.IsolatedAsyncioTestCase):
    def load(self, language, *replies):
        module, calls = load_chapter(language), []
        module.query = fake_query(replies, calls)
        return module, calls

    async def test_retry_budget(self):
        for language in LANGUAGES:
            for status, attempts in ((400, 1), (401, 1), (429, 3), (500, 3)):
                with self.subTest(language=language, status=status):
                    module, calls = self.load(language, api_error(status))
                    with patch("asyncio.sleep", new=AsyncMock()):
                        with self.assertRaises(module.RunFailed) as caught:
                            await module.run_with_retry("p", module.base_options(ROOT))
                    self.assertEqual((caught.exception.status, len(calls)), (status, attempts))

    async def test_only_completed_runs_count_as_success(self):
        unusable = (
            result(stop_reason="refusal"),
            result(stop_reason="max_tokens"),
            result(subtype="error_max_turns", is_error=True),
            result(subtype="error_max_budget_usd", is_error=True),
            None,
        )
        for language in LANGUAGES:
            for reply in unusable:
                with self.subTest(language=language, reply=reply):
                    module, calls = self.load(language, reply)
                    with self.assertRaises(module.RunFailed):
                        await module.run_with_retry("p", module.base_options(ROOT))
                    self.assertEqual(len(calls), 1)
            for reason in ("end_turn", "tool_use"):
                module, _ = self.load(language, result(stop_reason=reason, result="ok"))
                self.assertEqual((await module.run_once("p", module.base_options(ROOT))).text, "ok")

    async def test_missing_output_and_unknown_stops_are_failures(self):
        schema = {"output_format": {"type": "json_schema", "schema": {}}}
        for language in LANGUAGES:
            for reply, options in ((result(result="text only"), schema), (result(stop_reason=None), {}),
                                   (result(stop_reason="pause_turn"), {})):
                with self.subTest(language=language, reply=reply):
                    module, calls = self.load(language, reply)
                    with self.assertRaises(module.RunFailed):
                        await module.run_with_retry("p", module.base_options(ROOT, **options))
                    self.assertEqual(len(calls), 1)

    async def test_cost_includes_failed_attempts(self):
        for language in LANGUAGES:
            with self.subTest(language=language), patch("asyncio.sleep", new=AsyncMock()):
                module, _ = self.load(language, api_error(529), api_error(529), result(result="ok"))
                outcome = await module.run_with_retry("p", module.base_options(ROOT))
                self.assertAlmostEqual(outcome.cost_usd, 0.3)
                module, _ = self.load(language, api_error(529))
                with self.assertRaises(module.RunFailed) as caught:
                    await module.run_with_retry("p", module.base_options(ROOT))
                self.assertAlmostEqual(caught.exception.cost_usd, 0.3)

    async def test_iteration_returns_the_accepted_draft(self):
        for language in LANGUAGES:
            with self.subTest(language=language), tempfile.TemporaryDirectory() as folder:
                contract = Path(folder) / "a.md"
                contract.write_text("Fees may\nrise at any time.", encoding="utf-8")
                module, calls = self.load(language, risks("invented"), risks("rise at any time", level="high"))
                report = await module.review_contract(contract)
                self.assertEqual([item["quote"] for item in report["risks"]], ["rise at any time"])
                self.assertTrue(report["needs_lawyer"])
                self.assertAlmostEqual(report["cost_usd"], 0.2)
                self.assertIn("invented", calls[1])
                self.assertTrue(all(prompt.endswith(contract.read_text(encoding="utf-8")) for prompt in calls))

                module, calls = self.load(language, risks("invented"))
                with self.assertRaises(module.RunFailed):
                    await module.review_contract(contract)
                self.assertEqual(len(calls), 3)

    async def test_batch_stops_on_outage_and_resumes(self):
        for language in LANGUAGES:
            with self.subTest(language=language), tempfile.TemporaryDirectory() as folder:
                paths = []
                for name in ("a", "b", "c"):
                    paths.append(Path(folder) / f"{name}.md")
                    paths[-1].write_text(f"clause {name}", encoding="utf-8")
                cache = Path(folder) / "cache"
                module, calls = self.load(language, risks("clause a"), api_error(401))
                reports, failures = await module.review_all(paths, cache, limit=1)
                self.assertEqual([item["contract"] for item in reports], ["a.md"])
                self.assertEqual((set(failures), len(calls)), ({"b.md", "c.md"}, 2))

                module, calls = self.load(language, risks("clause"))
                reports, failures = await module.review_all(paths, cache)
                self.assertEqual((len(reports), failures, len(calls)), (3, {}, 2))

    async def test_identical_contracts_and_empty_folders(self):
        for language in LANGUAGES:
            with self.subTest(language=language), tempfile.TemporaryDirectory() as folder:
                module, calls = self.load(language, risks("same clause", level="high"), risks("same clause"))
                with contextlib.redirect_stderr(io.StringIO()) as errors:
                    self.assertEqual(await module.main(Path(folder)), 1)
                self.assertTrue(errors.getvalue())
                paths = [Path(folder) / f"{name}.md" for name in "ab"]
                for path in paths:
                    path.write_text("same clause", encoding="utf-8")
                for run in (1, 2):
                    reports, errors = await module.review_all(paths, Path(folder) / "cache")
                    self.assertFalse(errors)
                    self.assertEqual([item["contract"] for item in reports], ["a.md", "b.md"])
                    self.assertEqual(len(calls), 1)
                    self.assertTrue(all(item["needs_lawyer"] for item in reports))
                    self.assertAlmostEqual(sum(r["cost_usd"] for r in reports), 0.1 if run == 1 else 0.0)
                    self.assertEqual([r["cached"] for r in reports], [run == 2, run == 2])

    async def test_blank_contracts_never_reach_the_cache_or_model(self):
        for language in LANGUAGES:
            with self.subTest(language=language), tempfile.TemporaryDirectory() as folder:
                module, calls = self.load(language, risks())
                blank, valid = [Path(folder) / name for name in ("empty.md", "valid.md")]
                blank.write_text(" \t\n", encoding="utf-8")
                valid.write_text("valid contract", encoding="utf-8")
                with patch.object(module, "cache_file", wraps=module.cache_file) as lookup:
                    reports, failures = await module.review_all([blank, valid], Path(folder) / "cache")
                    self.assertEqual([r["contract"] for r in reports], [valid.name])
                    self.assertEqual(failures, {blank.name: {"reason": "empty_contract", "cost_usd": 0.0}})
                    lookup.assert_called_once_with("valid contract", Path(folder) / "cache")
                for source in (None, ""):
                    with self.assertRaisesRegex(module.RunFailed, "empty_contract"):
                        await module.review_contract(blank, source=source)
                self.assertEqual(len(calls), 1)

    async def test_queued_contracts_use_the_same_text_for_review_quotes_and_cache(self):
        for language in LANGUAGES:
            with self.subTest(language=language), tempfile.TemporaryDirectory() as folder:
                paths = [Path(folder) / name for name in ("0.md", "a.md", "b.md")]
                for path, text in zip(paths, ("first", "fee doubles", "fee doubles")):
                    path.write_text(text, encoding="utf-8")
                cache = Path(folder) / "cache"
                module = load_chapter(language)
                calls = []

                async def query(*, prompt, options):
                    calls.append((prompt, options.tools))
                    if len(calls) == 1:
                        paths[1].write_text("fee fixed", encoding="utf-8")
                        yield risks("first")
                    else:
                        # A file-reading agent sees the edit when its turn arrives.
                        text = paths[1].read_text(encoding="utf-8") if options.tools else prompt
                        if "fee doubles" in text:
                            yield risks("fee doubles", level="high")
                        else:
                            yield risks("fee fixed")

                module.query = query
                reports, failures = await module.review_all(paths, cache, limit=1)
                self.assertEqual(failures, {})
                self.assertEqual([r["needs_lawyer"] for r in reports], [False, True, True])
                self.assertEqual([r["cost_usd"] for r in reports], [0.1, 0.1, 0.0])
                self.assertIn("fee doubles", calls[1][0])
                self.assertEqual(calls[1][1], [])

                reports, failures = await module.review_all(paths, cache, limit=1)
                self.assertEqual((failures, len(calls)), ({}, 3))
                self.assertEqual([r["needs_lawyer"] for r in reports], [False, False, True])
                self.assertEqual([r["cached"] for r in reports], [True, False, True])
                self.assertEqual([r["cost_usd"] for r in reports], [0.0, 0.1, 0.0])

    async def test_failed_review_keeps_all_draft_costs_once(self):
        for language in LANGUAGES:
            for final in (risks("invented"), api_error(400)):
                with self.subTest(language=language, final=final), tempfile.TemporaryDirectory() as folder:
                    paths = [Path(folder) / f"{name}.md" for name in "ab"]
                    for path in paths:
                        path.write_text("same clause", encoding="utf-8")
                    replies = [risks("invented"), risks("invented"), final]
                    module, calls = self.load(language, *replies)
                    with self.assertRaises(module.RunFailed) as caught:
                        await module.review_contract(paths[0])
                    self.assertAlmostEqual(caught.exception.cost_usd, 0.3)

                    module, calls = self.load(language, *replies)
                    reports, errors = await module.review_all(paths, Path(folder) / "cache")
                    self.assertEqual((reports, len(calls)), ([], 3))
                    self.assertEqual(set(errors), {"a.md", "b.md"})
                    self.assertEqual(errors["a.md"]["reason"], errors["b.md"]["reason"])
                    self.assertAlmostEqual(sum(e["cost_usd"] for e in errors.values()), 0.3)

    async def test_path_guard_denies_paths_outside_the_folder(self):
        for language in LANGUAGES:
            with self.subTest(language=language), tempfile.TemporaryDirectory() as parent:
                root = Path(parent) / "contracts"
                root.mkdir()
                (Path(parent) / "secret").write_text("x")
                (root / "link").symlink_to(Path(parent) / "secret")
                module, calls = self.load(language)
                with self.assertRaises(ValueError):
                    await module.review_all([root / "link"], root / "cache")
                self.assertEqual(calls, [])
                guard = module.path_guard(root)
                for raw, allowed in (("a.md", True), (str(root / "a.md"), True), ("../secret", False),
                                     ("link", False), ("/etc/hosts", False), ("", False)):
                    decision = await guard({"tool_input": {"file_path": raw}, "cwd": str(root)}, None, None)
                    self.assertEqual(decision == {}, allowed, raw)


if __name__ == "__main__":
    unittest.main()
