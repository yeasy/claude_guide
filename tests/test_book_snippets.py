"""Run the code printed in the chapters, in both editions, against local stand-ins."""

import asyncio
import contextlib
import copy
import io
import json
import logging
import os
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace as NS
from unittest import mock


ROOT = Path(__file__).resolve().parents[1]
EDITIONS = ("", "en/")
DEFINES = r"^(?:async def|def|class) {0}\b|^{0} = "


def blocks(edition: str, page: str, language: str = "python") -> list[str]:
    text = (ROOT / edition / page).read_text(encoding="utf-8")
    pattern = rf"^(`{{3,}}){language}\n(.*?)^\1\s*$"
    return [match[2] for match in re.finditer(pattern, text, re.MULTILINE | re.DOTALL)]


def load(edition: str, page: str, *symbols: str, **names) -> dict:
    """Execute the blocks that define the given names, with SDK modules stubbed out."""
    sdk = {
        "anthropic": NS(Anthropic=mock.Mock(), AsyncAnthropic=mock.Mock()),
        "claude_agent_sdk": names.pop("agent_sdk", NS()),
    }
    chosen = [
        block for block in blocks(edition, page)
        if any(re.search(DEFINES.format(symbol), block, re.MULTILINE) for symbol in symbols)
    ]
    if not chosen:
        raise AssertionError(f"{edition}{page}: no block defines {symbols}")
    namespace = {"__name__": "book", **names}
    with mock.patch.dict(sys.modules, sdk):
        for block in chosen:
            exec(compile(block, edition + page, "exec"), namespace)
    return namespace


def reply(text: str | None = None, stop: str = "end_turn", *calls, container=None):
    content = [NS(type="thinking", thinking="", signature="sig")]
    if text is not None:
        content.append(NS(type="text", text=text))
    return NS(content=content + list(calls), stop_reason=stop, container=container)


def tool_call(call_id: str, name: str, **arguments):
    return NS(type="tool_use", id=call_id, name=name, input=arguments)


def client(*replies):
    fake = mock.Mock()
    fake.messages.create.side_effect = list(replies)
    return fake


class BookSnippetTests(unittest.TestCase):
    def each(self, page: str, *symbols: str, **names):
        """Yield the namespace of each edition; tracebacks name the page that failed."""
        for edition in EDITIONS:
            with self.subTest(edition=edition or "zh"):
                yield load(edition, page, *symbols, **names)


class PromptAndToolTests(BookSnippetTests):
    def test_quickstart_prints_only_complete_replies(self):
        for edition in EDITIONS:
            script = next(b for b in blocks(edition, "01_intro/1.5_quickstart.md") if "messages.create" in b)
            for stop, accepted in (("end_turn", True), ("refusal", False), ("max_tokens", False)):
                with self.subTest(edition=edition or "zh", stop=stop):
                    sdk = NS(Anthropic=lambda stop=stop: client(reply("hello", stop)))
                    out = io.StringIO()
                    with mock.patch.dict(sys.modules, {"anthropic": sdk}), contextlib.redirect_stdout(out):
                        if accepted:
                            exec(script, {})
                        else:
                            with self.assertRaises(RuntimeError):
                                exec(script, {})
                    self.assertEqual(out.getvalue(), "hello\n" if accepted else "")

    def test_prompt_evals_score_exact_matches(self):
        for ns in self.each("02_prompt/2.7_optimization.md", "run_evals"):
            answers = {case["input"]: json.dumps(case["expected"]) for case in ns["CASES"]}
            with contextlib.redirect_stdout(io.StringIO()):
                self.assertEqual(ns["run_evals"](answers.get, ns["CASES"]), 1.0)
                self.assertEqual(ns["run_evals"](lambda _: "", ns["CASES"]), 0.0)
                injected = {**answers, ns["CASES"][-1]["input"]: "OK"}
                self.assertAlmostEqual(ns["run_evals"](injected.get, ns["CASES"]), 2 / 3)
            with self.assertRaises(ValueError):
                ns["run_evals"](answers.get, [])

    def test_tool_loop_reports_failures_and_rejects_incomplete_replies(self):
        page = "03_tools/3.3_results.md"
        for ns in self.each(page, "process_query"):
            async def broken(city):
                raise TimeoutError(city)

            def ask(*replies):
                create = mock.AsyncMock(side_effect=list(replies))
                ns["client"] = NS(messages=NS(create=create))
                return asyncio.run(ns["process_query"]("q")), create

            ns["HANDLERS"]["broken"] = broken
            calls = [tool_call("a", "get_weather", city="X"), tool_call("b", "broken", city="X"),
                     tool_call("c", "missing"), tool_call("d", "get_weather", wrong=1)]
            first = reply(None, "tool_use", *calls, container=NS(id="box"))
            answer, create = ask(first, reply("done"))
            self.assertEqual(answer, "done")
            assistant, results = create.await_args.kwargs["messages"][1:3]
            self.assertIs(assistant["content"], first.content)
            self.assertEqual([item["tool_use_id"] for item in results["content"]], ["a", "b", "c", "d"])
            self.assertEqual([item.get("is_error", False) for item in results["content"]],
                             [False, True, True, True])
            self.assertIn("get_weather", results["content"][2]["content"])  # names the tools that exist
            self.assertEqual(create.await_args.kwargs["container"], "box")

            paused, create = ask(reply(None, "pause_turn"), reply("resumed"))
            self.assertEqual((paused, len(create.await_args.kwargs["messages"])), ("resumed", 2))

            for stop in ("refusal", "max_tokens", "schema_enforcement_failed", "unknown_reason"):
                ran = mock.AsyncMock()
                with mock.patch.dict(ns["HANDLERS"], get_weather=ran), self.assertRaises(RuntimeError):
                    ask(reply("partial", stop, tool_call("a", "get_weather", city="X")))
                ran.assert_not_awaited()
            ns["MAX_TURNS"] = 2
            with self.assertRaises(RuntimeError):
                ask(*[reply(None, "tool_use", calls[0])] * 5)


class ComputerUseTests(BookSnippetTests):
    def test_a_failed_action_halts_the_rest_of_the_batch(self):
        batch = [tool_call("1", "screenshot"), tool_call("2", "left_click"), tool_call("3", "type", text="x")]
        for ns in self.each("05_computer_use/5.2_loop.md", "run_batch"):
            def run(execute, approve):
                return ns["run_batch"](batch, execute, approve)

            done = mock.Mock(return_value="ok")
            self.assertEqual([r["is_error"] for r in run(done, lambda *_: True)], [False] * 3)

            done = mock.Mock(return_value="ok")
            results = run(done, lambda *_: False)
            self.assertEqual([r["is_error"] for r in results], [False, True, True])
            self.assertEqual([call.args[0] for call in done.call_args_list], ["screenshot"])
            self.assertEqual(results[2]["content"], ns["HALT"])

            failing = mock.Mock(side_effect=OSError("display"))
            self.assertEqual([r["is_error"] for r in run(failing, lambda *_: True)], [True] * 3)
            failing.assert_called_once()

    def test_the_action_loop_has_a_turn_limit(self):
        for ns in self.each("05_computer_use/5.2_loop.md", "run_task"):
            step = reply(None, "tool_use", tool_call("1", "screenshot"))
            ns["client"] = client(step, reply("done"))
            result = ns["run_task"]("t", lambda *_: "image", lambda *_: True)
            self.assertEqual(result.stop_reason, "end_turn")
            ns["client"] = client(*[step] * 5)
            with self.assertRaises(RuntimeError):
                ns["run_task"]("t", lambda *_: "image", lambda *_: True, max_turns=3)
            self.assertEqual(ns["client"].messages.create.call_count, 3)

    def test_form_filling_stops_at_the_first_unconfirmed_record(self):
        for edition in EDITIONS:
            source = next(b for b in blocks(edition, "05_computer_use/5.4_practical.md") if "DictReader" in b)
            with self.subTest(edition=edition or "zh"), tempfile.TemporaryDirectory() as folder:
                Path(folder, "customers.csv").write_text("name,address\nA,1\nB,2\nC,3\n", encoding="utf-8")
                saved, tasks = {"A"}, []

                def run_task(task, execute, approve):
                    tasks.append(task)
                    return NS(stop_reason="end_turn")

                ask_human = mock.Mock(return_value=False)
                ns = {"run_task": run_task, "execute": None, "ask_human": ask_human,
                      "capture_screen": lambda: None, "record_exists": lambda row: row["name"] in saved}
                with contextlib.chdir(folder), self.assertRaisesRegex(RuntimeError, "B"):
                    exec(source, ns)
                self.assertEqual(len(tasks), 1)
                self.assertTrue(ns["approve"]("type", {"text": "Main St"}))
                ask_human.assert_not_called()
                self.assertFalse(ns["approve"]("type", {"text": "Main St\n"}))
                self.assertFalse(ns["approve"]("key", {"text": "Return"}))


class SkillScriptTests(BookSnippetTests):
    def test_expense_script_reports_a_total_only_for_valid_files(self):
        cases = (
            ("date,item,amount\n2026-01-01,taxi,12.50\n2026-01-02,hotel,300\n", 0, "312.50", 0),
            ("date,item\n2026-01-01,taxi\n", 1, None, 1),
            ("date,item,amount\n2026-01-01,taxi,-5\n2026-01-02,bus,2\n2026-01-03,tip,abc\n", 1, None, 2),
            ("date,item,amount\n", 1, None, 1),
            ("date,item,amount\n2026-01-05,hotel,1,200.00\n", 1, None, 1),
        )
        for edition in EDITIONS:
            script = next(b for b in blocks(edition, "06_skills/6.4_custom.md") if "DictReader" in b)
            with tempfile.TemporaryDirectory() as folder:
                program, data = Path(folder, "check_expenses.py"), Path(folder, "in.csv")
                program.write_text(script, encoding="utf-8")
                for text, code, total, errors in cases:
                    with self.subTest(edition=edition or "zh", text=text):
                        data.write_text(text, encoding="utf-8")
                        done = subprocess.run([sys.executable, str(program), str(data)],
                                              capture_output=True, text=True, encoding="utf-8",
                                              env={**os.environ, "PYTHONIOENCODING": "utf-8"})
                        self.assertEqual(done.returncode, code, done.stderr)
                        report = json.loads(done.stdout)
                        self.assertEqual((report["total"], len(report["errors"])), (total, errors))


class ClaudeCodeTests(BookSnippetTests):
    def test_agent_runs_must_finish_to_count(self):
        class ResultMessage(NS):
            pass

        def result(**fields):
            return ResultMessage(**{"is_error": False, "subtype": "success", "stop_reason": "end_turn", **fields})

        cases = (
            ([result()], True),
            ([], False),
            ([result(is_error=True)], False),
            ([result(stop_reason="refusal")], False),
            ([result(stop_reason="max_tokens")], False),
        )
        for edition in EDITIONS:
            for messages, accepted in cases:
                with self.subTest(edition=edition or "zh", messages=messages):
                    async def query(prompt, options):
                        for message in messages:
                            yield message

                    sdk = NS(ClaudeAgentOptions=mock.Mock(), ResultMessage=ResultMessage, query=query)
                    ns = load(edition, "07_coding/7.3_sdk.md", "run_agent", agent_sdk=sdk)
                    with contextlib.redirect_stdout(io.StringIO()):
                        if accepted:
                            self.assertIs(asyncio.run(ns["run_agent"]("p", None)), messages[0])
                        else:
                            with self.assertRaises(RuntimeError):
                                asyncio.run(ns["run_agent"]("p", None))

    @unittest.skipUnless(shutil.which("jq") and shutil.which("git"), "needs jq and git")
    def test_hook_scripts(self):
        def run(script, folder, stdin="", path=None):
            environment = {**os.environ, "PATH": f"{path}:{os.environ['PATH']}"} if path else None
            return subprocess.run(["bash", "-c", script], cwd=folder, input=stdin, env=environment,
                                  capture_output=True, text=True, encoding="utf-8")

        for edition in EDITIONS:
            scripts = blocks(edition, "07_coding/7.6_advanced.md", "bash")
            guard = next(s for s in scripts if "check-push.sh" in s)
            checks = next(s for s in scripts if "run-tests.sh" in s)
            with self.subTest(edition=edition or "zh"), tempfile.TemporaryDirectory() as folder:
                subprocess.run(["git", "init", "-q", "-b", "main", folder], check=True)

                def push(command):
                    done = run(guard, folder, json.dumps({"tool_input": {"command": command}}))
                    self.assertEqual(done.returncode, 0, done.stderr)
                    return json.loads(done.stdout)["hookSpecificOutput"]["permissionDecision"] if done.stdout else None

                for command in ("git push", "git push origin main", "npm test && git push"):
                    self.assertEqual(push(command), "deny", command)
                self.assertIsNone(push("git status"))
                self.assertEqual(run(guard, folder, "not json").returncode, 2)
                subprocess.run(["git", "-C", folder, "symbolic-ref", "HEAD", "refs/heads/topic"], check=True)
                self.assertIsNone(push("git push"))

                npm = Path(folder, "bin", "npm")
                npm.parent.mkdir()
                npm.write_text('#!/bin/sh\nprintf \'1 "failed"\\n\'\nexit 1\n')
                npm.chmod(0o755)
                output = json.loads(run(checks, folder, path=npm.parent).stdout)["hookSpecificOutput"]
                self.assertEqual(output["hookEventName"], "PostToolUse")
                self.assertIn('1 "failed"', output["additionalContext"])
                npm.write_text("#!/bin/sh\necho ok\n")
                self.assertEqual(run(checks, folder, path=npm.parent).stdout, "")


class MemoryPathTests(BookSnippetTests):
    def test_memory_paths_stay_inside_the_user_folder(self):
        for ns in self.each("08_agent/8.3_memory.md", "resolve_memory_path"):
            with tempfile.TemporaryDirectory() as parent:
                root = Path(parent, "memory")
                root.mkdir()
                Path(parent, "secret").write_text("x")
                (root / "link").symlink_to(Path(parent, "secret"))
                for path in ("/memories", "/memories/", "/memories/a.md", "/memories/d/../a.md"):
                    self.assertTrue(ns["resolve_memory_path"](root, path).is_relative_to(root.resolve()), path)
                for path in ("", "/etc/passwd", "/memoriesx/a", "/memories/../secret", "/memories/../../x",
                             "/memories/link"):
                    with self.assertRaises(ValueError, msg=path):
                        ns["resolve_memory_path"](root, path)


class BusinessCaseTests(BookSnippetTests):
    def test_confirmations_are_bound_to_user_arguments_and_time(self):
        for edition in EDITIONS:
            with self.subTest(edition=edition or "zh"):
                backend, dialog = mock.Mock(return_value={"ok": True}), mock.Mock()
                ns = load(edition, "09_practical/9.1_customer_service.md", "call_tool",
                          backend=backend, show_confirm_dialog=dialog)
                owner, other = {"user_id": "U1"}, {"user_id": "U2"}
                arguments = {"order_id": "O9", "amount": 5}
                self.assertNotIn("ok", ns["call_tool"](owner, "refund_order", arguments))
                backend.assert_not_called()
                token = dialog.call_args.args[1]
                arguments["amount"] = 500
                for session, value in ((other, token), (owner, "forged")):
                    self.assertIn("error", ns["on_user_confirmed"](session, value))
                self.assertEqual(ns["on_user_confirmed"](owner, token), {"ok": True})
                backend.assert_called_once_with("refund_order", user_id="U1", idempotency_key=token,
                                                order_id="O9", amount=5)
                self.assertEqual(ns["on_user_confirmed"](owner, token), {"ok": True})
                backend.assert_called_once()

                ns["call_tool"](owner, "refund_order", {"order_id": "O9", "amount": 5})
                with mock.patch("time.time", return_value=4e9):
                    self.assertIn("error", ns["on_user_confirmed"](owner, dialog.call_args.args[1]))
                for name, extra in (("get_latest_order", {"user_id": "U2"}), ("drop_table", {}),
                                    ("refund_order", {"order_id": "O9"})):
                    self.assertIn("error", ns["call_tool"](owner, name, extra))
                backend.assert_called_once()

    def test_handoff_revokes_only_the_current_conversations_pending_actions(self):
        for edition in EDITIONS:
            with self.subTest(edition=edition or "zh"):
                backend, dialog = mock.Mock(return_value={"ok": True}), mock.Mock()
                ns = load(edition, "09_practical/9.1_customer_service.md", "call_tool",
                          backend=backend, show_confirm_dialog=dialog)
                first, other = {"user_id": "U1"}, {"user_id": "U1"}
                for session, order in ((first, "O1"), (other, "O2")):
                    ns["call_tool"](session, "refund_order", {"order_id": order, "amount": 5})
                cancelled, active = [call.args[1] for call in dialog.call_args_list]
                ns["call_tool"](first, "transfer_to_human", {"reason": "requested"})
                self.assertIn("error", ns["on_user_confirmed"](first, cancelled))
                backend.assert_called_once_with("transfer_to_human", user_id="U1", reason="requested",
                                                cancelled=[("refund_order", {"order_id": "O1", "amount": 5})])
                self.assertEqual(ns["on_user_confirmed"](other, active), {"ok": True})
                self.assertEqual(backend.call_count, 2)

    def test_timed_out_confirmation_does_not_repeat_the_refund(self):
        for edition in EDITIONS:
            with self.subTest(edition=edition or "zh"):
                backend, dialog = mock.Mock(side_effect=TimeoutError), mock.Mock()
                ns = load(edition, "09_practical/9.1_customer_service.md", "call_tool",
                          backend=backend, show_confirm_dialog=dialog)
                session = {"user_id": "U1"}
                args = {"order_id": "O9", "amount": 5}
                for _ in range(2):
                    ns["call_tool"](session, "refund_order", args)
                token, second = [call.args[1] for call in dialog.call_args_list]
                for _ in range(2):
                    self.assertEqual(ns["on_user_confirmed"](session, token)["status"], "unknown")
                self.assertIn("error", ns["call_tool"](session, "refund_order", args))
                self.assertIn("error", ns["on_user_confirmed"](session, second))
                self.assertEqual(dialog.call_count, 2)
                backend.assert_called_once()
                backend.side_effect = None
                ns["call_tool"](session, "transfer_to_human", {"reason": "check refund"})
                self.assertEqual(backend.call_args.args[0], "transfer_to_human")
                self.assertEqual(ns["on_user_confirmed"](session, token)["status"], "unknown")

    def test_handoff_timeout_keeps_automation_paused_and_context_available(self):
        for edition in EDITIONS:
            with self.subTest(edition=edition or "zh"):
                backend, dialog = mock.Mock(side_effect=TimeoutError), mock.Mock()
                ns = load(edition, "09_practical/9.1_customer_service.md", "call_tool",
                          backend=backend, show_confirm_dialog=dialog)
                session = {"user_id": "U1"}
                args = {"order_id": "O9", "amount": 5}
                ns["call_tool"](session, "refund_order", args)
                token = dialog.call_args.args[1]
                result = ns["call_tool"](session, "transfer_to_human", {"reason": "requested"})
                self.assertEqual(result, {"status": "handoff_unknown"})
                self.assertEqual(session["handoff"], {"reason": "requested", "cancelled": [("refund_order", args)]})
                self.assertIn("error", ns["on_user_confirmed"](session, token))
                self.assertIn("error", ns["call_tool"](session, "refund_order", args))
                dialog.assert_called_once()
                backend.assert_called_once()

    def test_balance_sheet_sample_is_consistent_and_errors_are_found(self):
        for edition in EDITIONS:
            page = "09_practical/9.2_doc_processing.md"
            with self.subTest(edition=edition or "zh"):
                check = load(edition, page, "check_balance_sheet")["check_balance_sheet"]
                sample = next(json.loads(b) for b in blocks(edition, page, "json") if "total_assets" in b)
                self.assertEqual(check(sample), [])
                self.assertEqual(len(check({**sample, "total_assets": sample["total_assets"] * 10})), 2)
                self.assertEqual(len(check({**sample, "total_equity": None})), 1)
                self.assertEqual(len(check({**sample, "total_equity": 0})), 1)
                changed = {**sample, "total_assets": sample["total_assets"] + 1}
                scale = 1000 if edition else 10000
                self.assertEqual(len(check(changed)), 2)
                self.assertEqual(len(check(changed, tolerance=scale - 1)), 2)
                self.assertEqual(check(changed, tolerance=scale), [])
                self.assertTrue(check({**sample, "unit": None}))

    def test_code_review_never_reports_an_unfinished_run_as_clean(self):
        def finished(code=0, **fields):
            return NS(returncode=code, stdout=json.dumps({"is_error": False, **fields}), stderr="")

        for ns in self.each("09_practical/9.4_qa_test.md", "review"):
            def review(result, diff="diff --git a b"):
                with mock.patch("subprocess.run", side_effect=[result]):
                    return ns["review"](diff)

            for findings in ([], ["a.py:1 bug"]):
                self.assertEqual(review(finished(structured_output={"findings": findings})), findings)
            for bad in (finished(1, structured_output={"findings": []}), finished(is_error=True), finished(result="no"),
                        finished(is_error=True, structured_output={"findings": []}),
                        NS(returncode=0, stdout="", stderr=""), subprocess.TimeoutExpired("claude", 1)):
                with self.assertRaises(Exception):
                    review(bad)
            with self.assertRaises(ValueError):
                review(finished(structured_output={"findings": []}), diff=" \n")


class CostAndSafetyTests(BookSnippetTests):
    def test_routing_falls_back_to_the_middle_tier(self):
        for ns in self.each("10_optimization/10.4_selection.md", "BY_TASK", "route"):
            silent = client()
            self.assertEqual(ns["route"](silent, "q", "coding"), ns["SONNET"])
            silent.messages.create.assert_not_called()
            for answer, model in ((reply('{"level": "simple"}'), "HAIKU"), (reply('{"level": "hard"}'), "OPUS"),
                                  (reply(None, "refusal"), "SONNET"), (reply('{"level": "simple"}', "max_tokens"), "SONNET"),
                                  (reply('{"level": "other"}'), "SONNET"), (reply("[]"), "SONNET")):
                self.assertEqual(ns["route"](client(answer), "q"), ns[model])

    def test_cascade_passes_on_only_complete_failed_answers(self):
        def verify(text):
            return "" if text == "good" else "AssertionError"

        for ns in self.each("10_optimization/10.4_selection.md", "BY_TASK", "route", "cascade"):
            fake = client(reply("bad"), reply("good"))
            self.assertEqual(ns["cascade"](fake, "task", verify), "good")
            self.assertIn("AssertionError", fake.messages.create.call_args.kwargs["messages"][0]["content"])
            fake = client(reply("good", "max_tokens"), reply("good"))
            self.assertEqual(ns["cascade"](fake, "task", verify), "good")
            self.assertEqual(fake.messages.create.call_count, 2)
            self.assertEqual(fake.messages.create.call_args.kwargs["messages"][0]["content"], "task")
            self.assertIsNone(ns["cascade"](client(reply(None, "refusal"), reply("bad")), "task", verify))

    def test_cache_accounting_prices_each_kind_of_token(self):
        def usage(new, read=0, written=0, hour=0, output=0):
            return NS(input_tokens=new, cache_read_input_tokens=read, cache_creation_input_tokens=written,
                      cache_creation=NS(ephemeral_1h_input_tokens=hour), output_tokens=output)

        for ns in self.each("10_optimization/10.2_caching.md", "account"):
            price, million = ns["PRICE"], 1_000_000
            self.assertEqual(ns["account"](usage(0)), (0.0, 0.0))
            share, cost = ns["account"](usage(million, read=3 * million))
            self.assertAlmostEqual(share, 0.75)
            self.assertAlmostEqual(cost, price["input"] + 3 * price["read"])
            _, cost = ns["account"](usage(0, written=3 * million, hour=million, output=million))
            self.assertAlmostEqual(cost, 2 * price["write_5m"] + price["write_1h"] + price["output"])

    def test_moderation_fails_closed(self):
        cases = [(reply('{"violates": false}'), True)] + [(bad, False) for bad in (
            reply('{"violates": true}'), reply('{"violates": "false"}'), reply("{}"), reply("oops"),
            reply(None, "refusal"), reply('{"violates": false}', "max_tokens"), TimeoutError())]
        self.addCleanup(logging.disable, logging.NOTSET)
        logging.disable(logging.CRITICAL)
        for ns in self.each("11_safety/11.2_guardrail.md", "allowed"):
            for answer, expected in cases:
                self.assertIs(ns["allowed"](client(answer), "policy", "text"), expected)

    def test_tool_gate_approvals_are_exact_and_single_use(self):
        for ns in self.each("11_safety/11.2_guardrail.md", "ToolGate"):
            sent = []
            gate = ns["ToolGate"]({"search": lambda q: q, "send": lambda to: sent.append(to)}, {"search"})
            self.assertEqual(gate.run("1", "search", {"q": "a"})["status"], "ok")
            self.assertEqual(gate.run("1", "drop_table", {})["status"], "denied")
            self.assertEqual(gate.run("2", "send", {"to": "a"})["status"], "pending")
            gate.approve("2", "send", {"to": "a"})
            for call_id, to in (("2", "b"), ("3", "a")):
                self.assertEqual(gate.run(call_id, "send", {"to": to})["status"], "pending")
            self.assertEqual(gate.run("2", "send", {"to": "a"})["status"], "ok")
            self.assertEqual(gate.run("2", "send", {"to": "a"})["status"], "pending")
            self.assertEqual(sent, ["a"])

    def test_secrets_are_redacted(self):
        for ns in self.each("11_safety/11.5_adversarial.md", "redact"):
            for text in ("key sk-ant-" + "x" * 30, "用AKIAIOSFODNN7EXAMPLE登录", "OPENAI_API_KEY=abc", "password：hunter2"):
                cleaned, hits = ns["redact"](text)
                self.assertEqual((hits, "[REDACTED]" in cleaned), (1, True), text)
            self.assertEqual(ns["redact"]('{"password": "two words"}'), ('{"[REDACTED]}', 1))
            self.assertEqual(ns["redact"]("reset your password", ("",)), ("reset your password", 0))
            self.assertEqual(ns["redact"]("it is hunter2", ("hunter2",)), ("it is [REDACTED]", 1))

    def test_pseudonyms_are_stable_and_reversible(self):
        for ns in self.each("11_safety/11.6_compliance.md", "Pseudonymizer"):
            box = ns["Pseudonymizer"]()
            for text, kind in (("手机号是13800138000。", "PHONE"), ("电话+86 138-0013-8000", "PHONE"),
                               ("身份证11010519491231002X", "ID_CARD"), ("请联系alice@example.com处理", "EMAIL")):
                masked = box.mask(text)
                self.assertIn(f"[{kind}_", masked)
                self.assertEqual(box.mask(text), masked)
                self.assertEqual(box.restore(masked), text)
            self.assertNotIn("138", box.mask("0086 13800138000，008613800138000"))
            for number in ("138001380001234", "99913800138000"):
                self.assertEqual(box.mask(number), number)


class AppendixTests(unittest.TestCase):
    def test_tool_loop_answers_after_running_the_tool(self):
        for edition in EDITIONS:
            with self.subTest(edition=edition or "zh"):
                sources = blocks(edition, "12_appendix/12.1_api_ref.md")
                script = "\n".join(b for b in sources if b.startswith(("tools = [", "def get_weather")))
                requests, replies = [], [reply(None, "tool_use", tool_call("t1", "get_weather", location="Tokyo")),
                                         reply("sunny")]

                def create(**request):
                    requests.append(copy.deepcopy(request["messages"]))
                    return replies[len(requests) - 1]

                out = io.StringIO()
                with contextlib.redirect_stdout(out):
                    exec(script, {"client": NS(messages=NS(create=create))})
                self.assertEqual(out.getvalue().strip(), "sunny")
                self.assertEqual(requests[1][-1]["content"][0]["tool_use_id"], "t1")


if __name__ == "__main__":
    unittest.main()
