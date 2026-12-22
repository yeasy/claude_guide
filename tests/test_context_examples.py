"""Run the code in chapters 13.2 and 13.3 (both editions) with local stand-ins for Claude."""

import re
import sys
import tempfile
import types
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import Mock, patch


ROOT = Path(__file__).resolve().parents[1]


def load(language, name):
    path = ROOT / language / "13_advanced" / name
    blocks = re.findall(r"^```python\n(.*?)^```$", path.read_text(encoding="utf-8"), re.M | re.S)
    module = types.ModuleType("chapter_13")
    with patch.dict(sys.modules, {"chapter_13": module}):
        exec(compile("\n\n".join(blocks), str(path), "exec"), module.__dict__)
    return module


def client_replying(text, *, stop_reason="end_turn", source=None):
    citations = [SimpleNamespace(type="search_result_location", source=source)] if source else None
    content = [SimpleNamespace(type="thinking"), SimpleNamespace(type="text", text=text, citations=citations)]
    client = Mock()
    client.messages.create.return_value = SimpleNamespace(content=content, stop_reason=stop_reason)
    client.messages.batches.create.return_value = SimpleNamespace(id="batch_1")
    return client


class LongConversationTests(unittest.TestCase):
    def test_old_facts_return_within_budget_and_log_survives_restart(self):
        for language in ("", "en"):
            with self.subTest(language=language), tempfile.TemporaryDirectory() as folder:
                module, log = load(language, "13.2_infinite_chats.md"), Path(folder) / "log.jsonl"
                chat = module.Conversation(log, recent=4, excerpt_budget=60)
                chat.append("user", "The deployment window is Friday 22:00")
                for i in range(60):
                    chat.append("assistant" if i % 2 == 0 else "user", f"zzz {i}")
                restored = module.Conversation(log, recent=4, excerpt_budget=60)
                self.assertEqual(restored.turns, chat.turns)
                request = restored.request("When is the deployment window?")
                self.assertIn("Friday 22:00", request["messages"][-1]["content"])
                self.assertEqual(request["messages"][0]["role"], "user")
                self.assertLessEqual(len(request["messages"]), 5)
                used = sum(module.estimate_tokens(turn.text) for turn in restored.excerpts("zzz"))
                self.assertTrue(0 < used <= 60)

    def test_incomplete_answers_are_not_logged(self):
        for language in ("", "en"):
            with self.subTest(language=language), tempfile.TemporaryDirectory() as folder:
                module, log = load(language, "13.2_infinite_chats.md"), Path(folder) / "log.jsonl"
                chat = module.Conversation(log)
                for reason in ("refusal", "max_tokens"):
                    with self.assertRaises(RuntimeError):
                        chat.ask(client_replying("partial", stop_reason=reason), "q")
                self.assertFalse(log.exists())
                self.assertEqual(chat.ask(client_replying("done"), "q"), "done")
                self.assertEqual([turn.text for turn in chat.turns], ["q", "done"])

    def test_cost_table_matches_the_code(self):
        for language in ("", "en"):
            module = load(language, "13.2_infinite_chats.md")
            text = (ROOT / language / "13_advanced/13.2_infinite_chats.md").read_text(encoding="utf-8")
            for rounds in (50, 500):
                costs = [module.conversation_cost(name, rounds=rounds) for name in ("full", "cached", "selected")]
                row = f"| {rounds} | " + " | ".join(f"${cost:.2f}" for cost in costs) + " |"
                self.assertIn(row, text)
            self.assertGreater(
                module.conversation_cost("cached", rounds=500, rounds_per_visit=1),
                module.conversation_cost("full", rounds=500),
            )


class DocumentAnswerTests(unittest.TestCase):
    def test_printed_output_matches_the_program(self):
        for language in ("", "en"):
            path = ROOT / language / "13_advanced/13.3_context_engineering.md"
            blocks = re.findall(r"^```python\n(.*?)^```$", path.read_text(encoding="utf-8"), re.M | re.S)
            with patch("builtins.print") as output:
                exec("\n\n".join(blocks), {"__name__": "__main__"})
            printed = "\n".join(str(call.args[0]) for call in output.call_args_list)
            self.assertIn(f"```text\n{printed}\n```", path.read_text(encoding="utf-8"))

    def test_answer_cites_sources_and_skips_the_call_without_evidence(self):
        for language in ("", "en"):
            with self.subTest(language=language):
                module = load(language, "13.3_context_engineering.md")
                retriever = module.Retriever(module.DOCS)
                question = module.DOCS[0].title
                client = client_replying("ok", source="docs/ssl.md")
                self.assertEqual(module.answer(client, retriever, question), {"text": "ok", "sources": ["docs/ssl.md"]})
                request = client.messages.create.call_args.kwargs
                self.assertNotIn(module.DOCS[0].text, request["system"])
                client = client_replying("unused")
                self.assertEqual(module.answer(client, retriever, "qqqq")["sources"], [])
                client.messages.create.assert_not_called()
                with self.assertRaises(RuntimeError):
                    module.answer(client_replying("x", stop_reason="max_tokens"), retriever, question)

    def test_batch_is_submitted_and_clip_marks_the_gap(self):
        for language in ("", "en"):
            with self.subTest(language=language):
                module = load(language, "13.3_context_engineering.md")
                client = client_replying("unused")
                questions = [module.DOCS[0].title, module.DOCS[2].title]
                self.assertEqual(module.submit_batch(client, module.Retriever(module.DOCS), questions), "batch_1")
                requests = client.messages.batches.create.call_args.kwargs["requests"]
                self.assertEqual([item["custom_id"] for item in requests], ["q-0", "q-1"])
                clipped = module.clip("\n".join(map(str, range(100))), max_lines=9).splitlines()
                self.assertEqual((clipped[0], clipped[-1], len(clipped)), ("0", "99", 10))
                self.assertIn("91", clipped[6])


if __name__ == "__main__":
    unittest.main()
