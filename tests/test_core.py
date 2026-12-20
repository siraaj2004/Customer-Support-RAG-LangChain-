import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from support_agent.evaluation.metrics import calculate_metrics
from support_agent.graph.workflow import run_workflow
from support_agent.rag.chunking import split_text
from support_agent.security.pii_redaction import redact_pii
from support_agent.services.ticket_service import create_ticket, get_ticket


class TestCore(unittest.TestCase):
    def test_chunking(self):
        chunks = split_text("Hello world. " * 100, chunk_size=100, chunk_overlap=10)
        self.assertGreater(len(chunks), 1)
        self.assertTrue(all(len(c) <= 100 for c in chunks))

    def test_pii_redaction(self):
        cleaned = redact_pii("Mail me at a@example.com or call 9876543210")
        self.assertNotIn("a@example.com", cleaned)
        self.assertNotIn("9876543210", cleaned)

    def test_metrics_perfect(self):
        result = calculate_metrics(["a", "b"], ["a", "b"])
        self.assertEqual(result["accuracy"], 1.0)
        self.assertEqual(result["f1_score"], 1.0)

    def test_ticket(self):
        ticket = create_ticket("cust-1", "Cannot login")
        self.assertEqual(get_ticket(ticket["ticket_id"])["status"], "Open")

    def test_workflow_answers_return_policy(self):
        result = run_workflow("What is the return policy?", customer_id="test-1")
        self.assertIn("30 days", result["answer"])
        self.assertFalse(result["need_human"])

    def test_workflow_handoff_for_unknown(self):
        result = run_workflow("What is the capital of Mars colony zqx?", customer_id="test-2")
        self.assertTrue(result["need_human"])


if __name__ == "__main__":
    unittest.main()
