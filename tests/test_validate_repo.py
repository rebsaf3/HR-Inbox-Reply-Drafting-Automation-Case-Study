"""Regression tests for fixture validation, not for an AI workflow."""

import copy
import importlib.util
import json
import tempfile
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location("validate_repo", ROOT / "scripts/validate_repo.py")
validator = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(validator)


class FixtureValidationTests(unittest.TestCase):
    def setUp(self):
        files = (
            "examples/approved_knowledge.json", "examples/routing_map.json",
            "examples/sample_email_payload.json", "examples/sample_audit_record.json",
            "tests/evaluation_cases.json",
        )
        self.data = [json.loads((ROOT / name).read_text(encoding="utf-8")) for name in files]
        self.reply = (ROOT / "examples/sample_reply_body.txt").read_text(encoding="utf-8")

    def check(self):
        validator.validate_contract(*self.data, self.reply)

    def test_published_contract_is_consistent(self):
        self.check()

    def test_non_synthetic_fixture_is_rejected(self):
        for index in (0, 2, 3, 4):
            with self.subTest(fixture=index):
                original = self.data[index]["synthetic"]
                self.data[index]["synthetic"] = False
                with self.assertRaisesRegex(ValueError, "synthetic"):
                    self.check()
                self.data[index]["synthetic"] = original

    def test_missing_source_ownership_is_rejected(self):
        del self.data[0]["sources"][0]["owner_role"]
        with self.assertRaisesRegex(ValueError, "missing required fields"):
            self.check()

    def test_duplicate_source_is_rejected(self):
        self.data[0]["sources"].append(copy.deepcopy(self.data[0]["sources"][0]))
        with self.assertRaisesRegex(ValueError, "duplicate source"):
            self.check()

    def test_expired_base_source_is_rejected_at_review_boundary(self):
        self.data[0]["sources"][0]["review_due_at"] = self.data[0]["evaluation_time"]
        with self.assertRaisesRegex(ValueError, "not current"):
            self.check()

    def test_not_yet_effective_base_source_is_rejected(self):
        self.data[0]["sources"][0]["effective_at"] = "2026-12-21T00:00:00Z"
        with self.assertRaisesRegex(ValueError, "not current"):
            self.check()

    def test_unapproved_base_source_is_rejected(self):
        self.data[0]["sources"][0]["approval_status"] = "draft"
        with self.assertRaisesRegex(ValueError, "must be approved"):
            self.check()

    def test_non_example_and_deceptive_source_domains_are_rejected(self):
        for url in ("https://private.invalid/form", "https://example.com.evil.invalid/form",
                    "https://example.com@evil.invalid/form", "http://hr.example.com/form"):
            with self.subTest(url=url):
                self.data[0]["sources"][0]["employee_link"] = url
                with self.assertRaisesRegex(ValueError, "HTTPS example.com"):
                    self.check()

    def test_unknown_route_source_is_rejected(self):
        self.data[1]["routes"][0]["source_ids"] = ["MISSING"]
        with self.assertRaisesRegex(ValueError, "unknown source"):
            self.check()

    def test_source_category_mismatch_is_rejected(self):
        self.data[0]["sources"][0]["category"] = "other"
        with self.assertRaisesRegex(ValueError, "category mismatch"):
            self.check()

    def test_nonstandard_timestamp_is_rejected(self):
        self.data[2]["received_time"] = "2026_02_07T10_15_00"
        with self.assertRaises(ValueError):
            self.check()

    def test_audit_version_drift_is_rejected(self):
        self.data[3]["sources"][0]["version"] = "outdated"
        with self.assertRaisesRegex(ValueError, "source version mismatch"):
            self.check()

    def test_send_or_completed_review_is_rejected(self):
        for field, value in (("send_performed", True), ("review_status", "approved")):
            with self.subTest(field=field):
                original = self.data[3][field]
                self.data[3][field] = value
                with self.assertRaisesRegex(ValueError, "pending human review"):
                    self.check()
                self.data[3][field] = original

    def test_unauthorized_worked_example_is_rejected(self):
        self.data[2]["audience_scope"] = "other_audience"
        with self.assertRaisesRegex(ValueError, "not authorized"):
            self.check()

    def test_unapproved_reply_link_is_rejected(self):
        self.reply += "\nhttps://another.example.com/form\n"
        with self.assertRaisesRegex(ValueError, "only the approved link"):
            self.check()

    def test_reply_metadata_leak_is_rejected(self):
        self.reply += "\nreason_code=SOURCE_COVERS_REQUEST\n"
        with self.assertRaisesRegex(ValueError, "internal metadata"):
            self.check()

    def test_duplicate_case_id_is_rejected(self):
        self.data[4]["cases"][1]["id"] = self.data[4]["cases"][0]["id"]
        with self.assertRaisesRegex(ValueError, "duplicate case"):
            self.check()

    def test_unknown_candidate_and_candidate_limit_are_rejected(self):
        case = self.data[4]["cases"][0]
        for candidates in (["unknown"], ["one", "two", "three", "four"]):
            with self.subTest(candidates=candidates):
                case["candidate_routes"] = candidates
                with self.assertRaisesRegex(ValueError, "unknown case route|too many case candidates"):
                    self.check()

    def test_outcome_reason_mismatch_is_rejected(self):
        self.data[4]["cases"][0]["expected_reason"] = "MISSING_SOURCE"
        with self.assertRaisesRegex(ValueError, "outcome/reason mismatch"):
            self.check()

    def test_grounded_case_with_invalid_source_state_is_rejected(self):
        self.data[4]["cases"][0]["source_state"] = "expired"
        with self.assertRaisesRegex(ValueError, "source state/reason mismatch"):
            self.check()

    def test_grounded_case_without_source_is_rejected(self):
        self.data[4]["cases"][0]["fixture_source_ids"] = []
        with self.assertRaisesRegex(ValueError, "grounded case needs eligible source"):
            self.check()

    def test_incomplete_outcome_coverage_is_rejected(self):
        self.data[4]["cases"] = [c for c in self.data[4]["cases"] if c["expected_outcome"] != "HUMAN_REVIEW"]
        with self.assertRaisesRegex(ValueError, "all four outcomes"):
            self.check()


class RepositoryLinkTests(unittest.TestCase):
    def test_relative_links_and_external_links(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            (root / "target file.md").write_text("# Target\n", encoding="utf-8")
            readme = root / "README.md"
            readme.write_text("[Local](target%20file.md#section) [Web](https://example.com)\n"
                              "```text\n[Ignored](missing-example.md)\n```\n", encoding="utf-8")
            self.assertEqual(validator.validate_local_links(root, [readme]), 1)

    def test_missing_local_link_is_rejected(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            readme = root / "README.md"
            readme.write_text("[Missing](missing.md)\n", encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "missing linked file"):
                validator.validate_local_links(root, [readme])

    def test_link_outside_repository_is_rejected(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            readme = root / "README.md"
            readme.write_text("[Escape](../outside.md)\n", encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "escapes repository"):
                validator.validate_local_links(root, [readme])


if __name__ == "__main__":
    unittest.main()
