import unittest
from dataclasses import replace

from demo import Draft, FakeSender, Status, execute


class ApprovalTests(unittest.TestCase):
    def setUp(self):
        self.draft = Draft("student@example.invalid", "Practice message.")

    def test_no_approval_means_no_attempt(self):
        sender = FakeSender()
        self.assertEqual(execute(self.draft, None, sender).status, Status.WAITING)
        self.assertEqual(sender.attempts, [])

    def test_changed_recipient_or_body_needs_new_approval(self):
        for change in ({"recipient": "other@example.invalid"}, {"body": "Edited"}):
            with self.subTest(change=change):
                sender = FakeSender()
                edited = replace(self.draft, **change)
                self.assertEqual(execute(edited, self.draft, sender).status, Status.WAITING)
                self.assertEqual(sender.attempts, [])

    def test_approved_result_has_receipt(self):
        sender = FakeSender()
        result = execute(self.draft, self.draft, sender)
        self.assertEqual(result.status, Status.SENT)
        self.assertEqual(result.receipt, "simulated-receipt-001")
        self.assertEqual(sender.attempts, [self.draft])

    def test_definite_rejection_is_not_sent(self):
        sender = FakeSender("reject")
        result = execute(self.draft, self.draft, sender)
        self.assertEqual(result.status, Status.FAILED)
        self.assertIsNone(result.receipt)

    def test_missing_receipt_is_unknown_and_not_retried(self):
        sender = FakeSender("no-receipt")
        result = execute(self.draft, self.draft, sender)
        self.assertEqual(result.status, Status.UNKNOWN)
        self.assertIsNone(result.receipt)
        self.assertEqual(sender.attempts, [self.draft])


if __name__ == "__main__":
    unittest.main()
