from pathlib import Path
import unittest


ROOT = Path(__file__).resolve().parents[1]


def read(relative_path):
    return " ".join((ROOT / relative_path).read_text().split())


class DraftIdRetentionTests(unittest.TestCase):
    def test_authorized_native_drafts_require_durable_attempt_records(self):
        transport = read(".agents/contracts/generation-transport.md")
        for requirement in (
            "## Native Draft ID retention",
            "projects/<project>/generations/<asset-stem>-<attempt-id>.md",
            "before submission",
            "before polling, downloading, review or another submission",
            "not only in chat",
            "do not wait for success or selection",
        ):
            with self.subTest(requirement=requirement):
                self.assertIn(requirement, transport)
        self.assertNotIn("save provenance only when requested", transport)
        self.assertNotIn("Save nothing by default", transport)

    def test_every_outcome_is_retained_without_replacing_identity(self):
        transport = read(".agents/contracts/generation-transport.md")
        for requirement in (
            "failed, cancelled, rejected, superseded and expired",
            "Never clear or replace a returned provider task ID",
            "new attempt ID and a separate record",
            "retain earlier observations",
            "read back the record",
        ):
            with self.subTest(requirement=requirement):
                self.assertIn(requirement, transport)

    def test_unknown_acceptance_and_local_write_failures_do_not_resubmit(self):
        transport = read(".agents/contracts/generation-transport.md")
        for requirement in (
            "missing or blank ID",
            "never invent an ID",
            "Local attempt IDs are not provider task IDs",
            "submission_unknown",
            "save failure stops further polling, review and submission",
            "retry only the local save",
            "never regenerate to repair persistence",
        ):
            with self.subTest(requirement=requirement):
                self.assertIn(requirement, transport)

    def test_promotion_keeps_source_identity_and_evidence_without_secrets(self):
        transport = read(".agents/contracts/generation-transport.md")
        for requirement in (
            "provider_task_id",
            "prompt SHA-256",
            "ordered reference hashes",
            "params.draft_task_id",
            "its own returned provider ID",
            "provider expiry",
            "not promotion permission",
            "Never persist credentials, account data, signed URLs or raw responses",
        ):
            with self.subTest(requirement=requirement):
                self.assertIn(requirement, transport)

    def test_prompt_only_defaults_and_no_runtime_boundary_remain(self):
        agents = read("AGENTS.md")
        self.assertIn("Save a draft under", agents)
        self.assertIn("only when the user explicitly asks", agents)
        self.assertIn("Mandatory native Draft attempt records", agents)
        self.assertIn("every returned native Draft ID", read("README.md"))
        policy = read(".agents/contracts/production-policy.md")
        self.assertIn("caller-owned native Draft attempt records", policy)
        self.assertIn("no task registry or spending ledger", policy)
        self.assertIn("future attempts only", read(".agents/contracts/generation-transport.md"))
        self.assertFalse((ROOT / ".agents/scripts/operation_store.py").exists())


if __name__ == "__main__":
    unittest.main()
