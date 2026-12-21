"""Run the bilingual 8.6 error-handling example without making API calls."""

import re
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import AsyncMock, Mock, patch


ROOT = Path(__file__).resolve().parents[1]


def load_agent(language):
    path = ROOT / language / "08_agent/8.6_agent_sdk_deep_dive.md"
    text = path.read_text(encoding="utf-8").split("### 8.6.13 ", 1)[1]
    blocks = re.findall(r"^```python\n(.*?)^```$", text, re.MULTILINE | re.DOTALL)
    namespace = {"__name__": "chapter"}
    client = Mock()
    client.messages.create = AsyncMock()
    with patch.dict("sys.modules", {"anthropic": Mock(AsyncAnthropic=Mock(return_value=client))}):
        exec("\n".join(blocks[:3]), namespace)
        agent = namespace["RobustAgent"]("test")
    agent.error_handler.logger = Mock()
    return agent, client.messages.create


class RobustAgentTests(unittest.IsolatedAsyncioTestCase):
    async def test_retry_budget_and_circuit(self):
        for language in ("", "en"):
            for status, attempts in ((400, 1), (401, 1), (500, 3)):
                with self.subTest(language=language, status=status):
                    agent, create = load_agent(language)
                    error = RuntimeError("request failed")
                    error.status_code = status
                    create.side_effect = error
                    with patch("asyncio.sleep", new=AsyncMock()):
                        result = await agent.process_with_error_handling({})
                        self.assertEqual(result["status"], "error")
                        self.assertEqual(create.await_count, attempts)
                        if status == 500:
                            self.assertTrue(agent.get_health_status()["circuit_breaker_open"])
                            await agent.process_with_error_handling({})
                            self.assertEqual(create.await_count, attempts)

    async def test_only_completed_text_counts_as_success(self):
        for language in ("", "en"):
            for reason in ("refusal", "max_tokens", "end_turn"):
                with self.subTest(language=language, reason=reason):
                    agent, create = load_agent(language)
                    create.return_value = SimpleNamespace(
                        content=[SimpleNamespace(type="text", text="reply")], stop_reason=reason
                    )
                    result = await agent.process_with_error_handling({})
                    self.assertEqual(result["status"], "success" if reason == "end_turn" else "error")
                    self.assertEqual(create.await_count, 1)
