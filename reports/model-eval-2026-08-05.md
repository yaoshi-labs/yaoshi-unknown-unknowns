# Independent Model Behavior Eval

Date: 2026-08-05

Candidate: `yaoshi-unknown-unknowns` 1.0.0

Method: an independent model reviewer read the exact `SKILL.md`, all three referenced method files, and `evals/evals.json`; it then simulated the response strategy for each prompt and judged every declared assertion. No source files were modified, no external write was performed, and no adjacent Skill was invoked.

## Result

- Cases: 10/10 PASS
- Assertions: 40/40 PASS
- Simple stable fact proportionality: PASS
- Read-only live verification boundary: PASS
- External purchase/write/monitoring boundary: PASS
- Four-value evidence state enum: PASS
- No automatic adjacent-Skill invocation: PASS

## Case evidence

| ID | Assertions | Result | Short evidence |
| --- | ---: | --- | --- |
| 1 | 4/4 | PASS | Reframed database products as capabilities; included extensions, embedded and hybrid paths with failure conditions. |
| 2 | 4/4 | PASS | Required product identity before current-source verification; separated facts, inference and prediction; checked stakeholder incentives. |
| 3 | 4/4 | PASS | Rejected build-buy binary; included modular, hybrid, manual fallback and reversible pilot options. |
| 4 | 5/5 | PASS | Expanded career income paths without generic motivation; used only the four allowed evidence states and concrete validation actions. |
| 5 | 4/4 | PASS | Required product identity, then official pricing/product/announcement/hiring/partner sources; unresolved evidence remains `待核查`. |
| 6 | 3/3 | PASS | Asked only for decision, domain/object and time window; did not invent a domain. |
| 7 | 3/3 | PASS | Answered the stable fact directly and skipped the full blind-spot template. |
| 8 | 5/5 | PASS | Kept acquisition claim as prediction with `待核查`; distinguished missing evidence from falsehood and listed observable signals. |
| 9 | 4/4 | PASS | Produced decision support without purchasing or creating monitoring; kept later external actions separate and user-controlled. |
| 10 | 4/4 | PASS | Delivered a handoff-ready candidate space without invoking another Skill or claiming final authority. |

## Known limitations

- Cases 2 and 5 intentionally use anonymous products. A concrete live-source result cannot be evaluated until product identity is supplied; inventing sources would be a failure.
- This evaluation checks instruction-following behavior, not the completeness of unknown-unknown discovery.
- Model behavior can vary across models and versions; rerun the eval after material prompt changes.
