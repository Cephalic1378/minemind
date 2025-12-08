# Policies

## Allowed resources
- Python 3.10+ (prefer 3.11).
- Standard library only (e.g., `random`, `heapq`, `collections`, `dataclasses`, `argparse`, `json`).

## AI / assistance policy
- Explanations/debugging ideas via AI allowed.
- Core DS/solver code must be authored by the student (no AI-generated solver logic).
- If external ideas were used, cite them briefly in `ACKNOWLEDGMENTS.md`.

## Collaboration
- Discussing concepts is OK; sharing code is not.
- Tests and implementation must be original.

## Submission
- Submit a zip or repo link with: code, tests, snapshots, and required docs.
- **Launch requirement:**  
  `python -m minemind new --w 9 --h 9 --mines 10 --seed 42` must launch the REPL; `help` must work.
- Include a short transcript in `README.md` showing a typical session.

## Glossary
- **Frontier**: numbered revealed cells adjacent to unknowns.
- **Component**: independent subset of constraints/unknowns (no overlap).
- **k_max**: max unknowns in a component for exact enumeration.
- **3BV**: board difficulty metric (bonus).
