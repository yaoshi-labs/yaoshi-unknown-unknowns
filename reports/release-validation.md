# Release Validation

Release candidate: `1.0.0`

Validated on: 2026-08-05

## Automated checks

| Check | Result | Evidence |
| --- | --- | --- |
| Required files, frontmatter, references, evidence states, interface policy, eval schemas | PASS | `python3 scripts/validate.py .` |
| Validator unit tests | PASS | `python3 -m unittest discover -s tests -v` (3 tests) |
| Python syntax | PASS | `PYTHONPYCACHEPREFIX=/tmp/yaoshi-unknown-unknowns-pycache python3 -m py_compile scripts/validate.py tests/test_validate.py` |
| JSON parse | PASS | `python3 -m json.tool evals/evals.json` |
| YAML parse | PASS | Ruby standard-library YAML parser |
| GitHub Actions versions | PASS | GitHub API latest releases: `actions/checkout@v7.0.1`, `actions/setup-python@v7.0.0` |
| Whitespace errors | PASS | `git diff --check` |
| Common secret patterns plus local identity markers | PASS | External release scanner; no findings in public text files |
| Independent model behavior eval | PASS | 10/10 cases and 40/40 assertions; see `reports/model-eval-2026-08-05.md` |
| Independent model trigger eval | PASS | 10/10 cases, 0 false positives, 0 false negatives; see `reports/trigger-eval-2026-08-05.md` |

## Evidence boundaries

- The 10 cases in `evals/evals.json` are behavior specifications; the independent evaluation records response strategies and assertion judgments, not full verbatim model transcripts.
- No live web lookup was possible for anonymous products in eval cases 2 and 5; correct behavior is to request identity before read-only verification.
- Structural checks cannot prove answer quality, publication rights, absence of every business secret, or correctness of live web evidence.
- A human reviewer must still inspect material changes before release.
