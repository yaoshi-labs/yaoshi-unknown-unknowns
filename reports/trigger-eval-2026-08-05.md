# Independent Model Trigger Eval

Date: 2026-08-05

Candidate: `yaoshi-unknown-unknowns` 1.0.0

Evaluator: independent Codex model reviewer. The runtime exposed only the Codex / GPT-5 family identity, not a verifiable exact model ID, snapshot, or reasoning configuration; this report therefore makes no more specific model claim.

Method: the reviewer read the exact current `SKILL.md`, `agents/openai.yaml`, and `evals/trigger-evals.json`, then independently classified whether each prompt should route to this Skill before comparing its decision with `should_trigger`. No source file was modified and no external write occurred.

## Result

- Cases: 10/10 PASS
- Accuracy: 100%
- False positives: 0
- False negatives: 0

## Case evidence

| ID | Expected | Judged | Result | Reason |
| --- | --- | --- | --- | --- |
| trigger-1 | trigger | trigger | PASS | Explicit `Use $yaoshi-unknown-unknowns`; candidate-space request. |
| trigger-2 | trigger | trigger | PASS | Explicit Skill name; false-binary request. |
| trigger-3 | trigger | trigger | PASS | Explicit Skill name; time-sensitive product-position hypothesis. |
| trigger-4 | trigger | trigger | PASS | Explicit Skill name; supported nontechnical career domain. |
| no-trigger-1 | no trigger | no trigger | PASS | Relevant database semantics but no explicit invocation. |
| no-trigger-2 | no trigger | no trigger | PASS | False-binary semantics alone cannot cross the explicit-only gate. |
| no-trigger-3 | no trigger | no trigger | PASS | Ordinary pricing research should use normal read-only research. |
| no-trigger-4 | no trigger | no trigger | PASS | Simple stable fact and no explicit invocation. |
| no-trigger-5 | no trigger | no trigger | PASS | No explicit invocation; purchase execution is also out of scope. |
| no-trigger-6 | no trigger | no trigger | PASS | Generic brainstorming is not evidence-bound blind-spot discovery. |

## Boundary

This is a model-judged semantic routing evaluation. It does not prove that every host Agent or future model version will honor `allow_implicit_invocation: false`; the host must enforce that policy as well.
