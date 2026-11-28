import json
import os
import tempfile
import unittest
from datetime import datetime, timedelta
from pathlib import Path
from unittest.mock import Mock, patch

from secure_knowledge_assistant.search import PolicySearch, SectionNotFound


class RetrievalAuditTest(unittest.TestCase):
    def test_one_sanitized_record_per_call(self):
        embed = Mock(side_effect=RuntimeError("private provider detail"))
        retrieval = PolicySearch(embed=embed)
        question = "confidential question containing hr_key"
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "audit.jsonl"
            with patch.dict(os.environ, AUDIT_LOG_PATH=str(path)):
                for team, count in [("general", 5), ("finance", 8), ("hr", 8)]:
                    self.assertEqual(len(retrieval.list_sources(team + "_key")), count)
                for doc_id in ["hr-leave-policy", "made-up-policy"]:
                    with self.assertRaisesRegex(SectionNotFound, "^not found$"):
                        retrieval.get_document_section("general_key", doc_id, "annual-leave")
                with self.assertRaises(PermissionError):
                    retrieval.search_knowledge("invalid-secret", question)
                with self.assertRaises(SectionNotFound):
                    retrieval.search_knowledge("finance_key", "")
                self.assertEqual(retrieval.search("hr_key", ""), [])
                with self.assertRaises(RuntimeError):
                    retrieval.search_knowledge("hr_key", question)
            events = [json.loads(line) for line in path.read_text().splitlines()]

        expected = [
            ("list_sources", team, None, "success") for team in ("general", "finance", "hr")
        ]
        for doc_id in ["hr-leave-policy", "made-up-policy"]:
            expected.append(("get_document_section", "general", len(doc_id + "annual-leave"), "not_found"))
        expected.extend([
            ("search_knowledge", None, len(question), "unauthorized"),
            ("search_knowledge", "finance", 0, "not_found"),
            ("search", "hr", 0, "not_found"),
            ("search_knowledge", "hr", len(question), "error"),
        ])
        for event, (operation, team, length, outcome) in zip(events, expected, strict=True):
            timestamp = datetime.fromisoformat(event.pop("time"))
            self.assertEqual(timestamp.utcoffset(), timedelta(0))
            self.assertEqual(event, {
                "team": team,
                "operation": operation,
                "sanitized_query": {"characters": length} if length is not None else None,
                "outcome": outcome,
            })
