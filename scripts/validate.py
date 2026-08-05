#!/usr/bin/env python3
"""Run deterministic structural checks for yaoshi-unknown-unknowns."""

from __future__ import annotations

import argparse
import json
import re
from pathlib import Path


REQUIRED_FILES = {
    "SKILL.md",
    "README.md",
    "LICENSE",
    "THIRD_PARTY_NOTICES.md",
    ".github/workflows/validate.yml",
    "agents/openai.yaml",
    "evals/evals.json",
    "evals/trigger-evals.json",
    "reports/model-eval-2026-08-05.md",
    "reports/release-validation.md",
    "reports/trigger-eval-2026-08-05.md",
    "scripts/validate.py",
    "tests/test_validate.py",
    "references/discovery-lenses.md",
    "references/epistemic-model.md",
    "references/evidence-and-prioritization.md",
}
ALLOWED_EVIDENCE_STATES = {"已证实", "强信号", "合理假设", "待核查"}


def validate(root: Path) -> dict[str, object]:
    root = root.resolve()
    failures: list[str] = []

    for relative in sorted(REQUIRED_FILES):
        if not (root / relative).is_file():
            failures.append(f"missing required file: {relative}")

    skill_path = root / "SKILL.md"
    skill = skill_path.read_text(encoding="utf-8") if skill_path.is_file() else ""
    if not skill.startswith("---\n"):
        failures.append("SKILL.md must start with YAML frontmatter")
    if not re.search(r"^name:\s*yaoshi-unknown-unknowns\s*$", skill, re.MULTILINE):
        failures.append("SKILL.md name must be yaoshi-unknown-unknowns")
    for token in (
        "仅在用户显式调用",
        "不声称枚举了全部未知",
        "至少用与当前问题相关的 3 类镜头",
        "必须脱离本 Skill 另行明确授权和执行",
    ):
        if token not in skill:
            failures.append(f"SKILL.md missing invariant: {token}")
    for state in sorted(ALLOWED_EVIDENCE_STATES):
        if state not in skill:
            failures.append(f"SKILL.md missing evidence state: {state}")

    references = set(re.findall(r"\]\((references/[^)]+\.md)\)", skill))
    for relative in sorted(references):
        if not (root / relative).is_file():
            failures.append(f"broken reference: {relative}")

    interface_path = root / "agents" / "openai.yaml"
    if interface_path.is_file():
        interface = interface_path.read_text(encoding="utf-8")
        for token in ("display_name:", "short_description:", "default_prompt:"):
            if token not in interface:
                failures.append(f"agents/openai.yaml missing field: {token[:-1]}")
        if not re.search(r"^\s*allow_implicit_invocation:\s*false\s*$", interface, re.MULTILINE):
            failures.append("agents/openai.yaml must disable implicit invocation")

    eval_path = root / "evals" / "evals.json"
    if eval_path.is_file():
        try:
            payload = json.loads(eval_path.read_text(encoding="utf-8"))
        except json.JSONDecodeError as exc:
            failures.append(f"evals/evals.json is invalid JSON: {exc}")
        else:
            if not isinstance(payload, dict) or payload.get("skill_name") != "yaoshi-unknown-unknowns":
                failures.append("eval skill_name does not match SKILL.md")
            evals = payload.get("evals")
            if not isinstance(evals, list) or len(evals) < 8:
                failures.append("evals/evals.json must contain at least 8 cases")
            else:
                ids = [case.get("id") for case in evals if isinstance(case, dict)]
                if len(ids) != len(evals) or len(set(ids)) != len(ids):
                    failures.append("eval IDs must be present and unique")
                for case in evals:
                    if not isinstance(case, dict) or not isinstance(case.get("prompt"), str):
                        failures.append("every eval case needs a string prompt")
                        break
                    if not isinstance(case.get("expected_output"), str):
                        failures.append("every eval case needs a string expected_output")
                        break
                    assertions = case.get("assertions")
                    if not isinstance(assertions, list) or not assertions or not all(isinstance(item, str) for item in assertions):
                        failures.append("every eval case needs a non-empty string assertions list")
                        break

    trigger_path = root / "evals" / "trigger-evals.json"
    if trigger_path.is_file():
        try:
            trigger_payload = json.loads(trigger_path.read_text(encoding="utf-8"))
        except json.JSONDecodeError as exc:
            failures.append(f"evals/trigger-evals.json is invalid JSON: {exc}")
        else:
            cases = trigger_payload.get("cases") if isinstance(trigger_payload, dict) else None
            if not isinstance(cases, list) or not cases:
                failures.append("evals/trigger-evals.json must contain cases")
            else:
                ids = [case.get("id") for case in cases if isinstance(case, dict)]
                if len(ids) != len(cases) or len(set(ids)) != len(ids):
                    failures.append("trigger eval IDs must be present and unique")
                for case in cases:
                    if (
                        not isinstance(case, dict)
                        or not isinstance(case.get("prompt"), str)
                        or not isinstance(case.get("should_trigger"), bool)
                        or not isinstance(case.get("reason"), str)
                    ):
                        failures.append("every trigger case needs id, prompt, boolean should_trigger, and reason")
                        break

    return {
        "ok": not failures,
        "root": str(root),
        "required_files": len(REQUIRED_FILES),
        "referenced_files": len(references),
        "failures": failures,
        "limitations": [
            "Structural checks do not execute model-based evals.",
            "Structural checks do not verify live web evidence or human judgment.",
        ],
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root", nargs="?", default=".")
    args = parser.parse_args()
    result = validate(Path(args.root))
    print(json.dumps(result, ensure_ascii=False, indent=2))
    if not result["ok"]:
        raise SystemExit(2)


if __name__ == "__main__":
    main()
