"""Run the evaluation program printed in appendix 12.6, in both editions."""

import contextlib
import io
import math
import re
import unittest
from pathlib import Path
from types import SimpleNamespace

ROOT = Path(__file__).resolve().parents[1]
RELATIVE = "12_appendix/12.6_model_comparison.md"
EDITIONS = (RELATIVE, f"en/{RELATIVE}")


def blocks(relative: str, language: str) -> list[str]:
    text = (ROOT / relative).read_text(encoding="utf-8")
    return re.findall(rf"^```{language}\n(.*?)^```$", text, re.M | re.S)


def load(relative: str, name: str = "chapter") -> dict:
    namespace = {"__name__": name}
    source = "\n\n".join(blocks(relative, "python")[:2])
    exec(compile(source, relative, "exec"), namespace)
    return namespace


class ModelSelectionExampleTests(unittest.TestCase):
    def test_printed_output_matches_the_chapter(self):
        for relative in EDITIONS:
            with self.subTest(path=relative):
                stdout = io.StringIO()
                with contextlib.redirect_stdout(stdout):
                    load(relative, "__main__")
                self.assertEqual(stdout.getvalue(), blocks(relative, "text")[0])

    def test_cost_per_success_counts_failed_runs(self):
        for relative in EDITIONS:
            with self.subTest(path=relative):
                ns = load(relative)
                replies = iter(["ok", "bad", "ok", "bad"])
                call = lambda prompt: ns["Reply"](next(replies), 1_000_000, 0, 1.0)
                case = ns["Case"]("q", lambda text: text == "ok")
                score = ns["evaluate"](ns["Candidate"]("m", 2.0, 10.0, call), [case], repeats=4)
                self.assertEqual(score.pass_rate, 0.5)
                self.assertEqual(score.cost_per_success, 4.0)

    def test_shortlist_keeps_real_trade_offs_and_drops_the_rest(self):
        for relative in EDITIONS:
            with self.subTest(path=relative):
                ns = load(relative)
                score = ns["Score"]
                scores = [
                    score("better", 0.99, 3.0, 1.0),
                    score("cheaper", 0.95, 1.0, 1.0),
                    score("dominated", 0.95, 2.0, 1.0),
                    score("below bar", 0.5, 0.1, 1.0),
                    score("never passes", 0.0, math.inf, 1.0),
                ]
                kept = [item.name for item in ns["shortlist"](scores, min_pass_rate=0.9)]
                self.assertEqual(kept, ["cheaper", "better"])

    def test_claude_adapter_scores_refusals_and_truncation_as_failures(self):
        for relative in EDITIONS:
            with self.subTest(path=relative):
                ns = load(relative)
                for stop_reason, expected in (("end_turn", "42"), ("refusal", ""), ("max_tokens", "")):
                    response = SimpleNamespace(
                        stop_reason=stop_reason,
                        content=[
                            SimpleNamespace(type="thinking", thinking="..."),
                            SimpleNamespace(type="text", text="42"),
                        ],
                        usage=SimpleNamespace(input_tokens=10, output_tokens=5),
                    )
                    client = SimpleNamespace(
                        messages=SimpleNamespace(create=lambda **kwargs: response)
                    )
                    reply = ns["claude_adapter"](client, "claude-sonnet-5-6")("q")
                    self.assertEqual((reply.text, reply.output_tokens), (expected, 5))


if __name__ == "__main__":
    unittest.main()
