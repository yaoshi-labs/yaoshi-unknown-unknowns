from __future__ import annotations

import importlib.util
import shutil
import tempfile
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location("skill_validator", ROOT / "scripts" / "validate.py")
MODULE = importlib.util.module_from_spec(SPEC)
assert SPEC.loader is not None
SPEC.loader.exec_module(MODULE)


class ValidateSkillTests(unittest.TestCase):
    def test_release_candidate_passes(self) -> None:
        result = MODULE.validate(ROOT)
        self.assertTrue(result["ok"], result["failures"])

    def test_missing_reference_fails(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            candidate = Path(temporary) / "candidate"
            shutil.copytree(ROOT, candidate, ignore=shutil.ignore_patterns(".git", "__pycache__"))
            (candidate / "references" / "epistemic-model.md").unlink()
            result = MODULE.validate(candidate)
            self.assertFalse(result["ok"])
            self.assertIn("missing required file: references/epistemic-model.md", result["failures"])

    def test_implicit_invocation_policy_is_required(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            candidate = Path(temporary) / "candidate"
            shutil.copytree(ROOT, candidate, ignore=shutil.ignore_patterns(".git", "__pycache__"))
            interface = candidate / "agents" / "openai.yaml"
            interface.write_text(
                interface.read_text(encoding="utf-8").replace(
                    "allow_implicit_invocation: false", "allow_implicit_invocation: true"
                ),
                encoding="utf-8",
            )
            result = MODULE.validate(candidate)
            self.assertFalse(result["ok"])
            self.assertIn("agents/openai.yaml must disable implicit invocation", result["failures"])


if __name__ == "__main__":
    unittest.main()
