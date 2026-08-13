from __future__ import annotations

import importlib.util
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location("validate_skills", ROOT / "scripts" / "validate_skills.py")
assert SPEC and SPEC.loader
VALIDATOR = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(VALIDATOR)


class SkillPackageTests(unittest.TestCase):
    def test_packages_pass_deterministic_validator(self) -> None:
        self.assertEqual(VALIDATOR.validate(), [])

    def test_outbound_queue_requires_fresh_dispatch_approval(self) -> None:
        text = (ROOT / "outbound-agent" / "SKILL.md").read_text(encoding="utf-8").lower()
        self.assertIn("due status is not authorization", text)
        self.assertIn("fresh send approval", text)

    def test_campaign_creation_does_not_imply_activation(self) -> None:
        text = (ROOT / "campaign-monitor" / "SKILL.md").read_text(encoding="utf-8").lower()
        self.assertIn("creation approval does not include activation", text)
        self.assertIn("leave it inactive", text)

    def test_linkedin_monitor_is_read_only_by_default(self) -> None:
        text = (ROOT / "linkedin-monitor" / "SKILL.md").read_text(encoding="utf-8").lower()
        self.assertIn("monitoring is read-only by default", text)


if __name__ == "__main__":
    unittest.main()
