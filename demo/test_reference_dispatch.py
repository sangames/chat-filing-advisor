"""Deterministic regressions for the synthetic reference action entry point."""

import unittest

from demo.dfmea_checks import dispatch_reference


class ReferenceDispatchTests(unittest.TestCase):
    def setUp(self):
        self.approved = {"type": "reference", "chat_id": "CH05", "project_id": "P2"}
        self.writes = []

    def writer(self, chat_id, project_id):
        self.writes.append((chat_id, project_id))
        return "verified"

    def assert_unapplied(self, proposed):
        self.assertEqual(dispatch_reference(self.approved, proposed, self.writer), "unapplied")
        self.assertEqual(self.writes, [])

    def test_missing_project_id(self):
        self.assert_unapplied({"type": "reference", "chat_id": "CH05"})

    def test_wrong_project_id(self):
        self.assert_unapplied({**self.approved, "project_id": "P3"})

    def test_wrong_chat_id(self):
        self.assert_unapplied({**self.approved, "chat_id": "CH09"})

    def test_wrong_action_type(self):
        self.assert_unapplied({**self.approved, "type": "move"})

    def test_exact_approved_action(self):
        self.assertEqual(dispatch_reference(self.approved, dict(self.approved), self.writer), "verified")
        self.assertEqual(self.writes, [("CH05", "P2")])
