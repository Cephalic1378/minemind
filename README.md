# MineMind (CLI) — MVP
Commands: show/open/flag/chord/new/save/load/quit.

# Quick Start
Run:
```bash
pip install -e .
python -m minemind new --w 9 --h 9 --mines 10 --seed 42

# Example Session

```bash
$ python -m minemind new --w 9 --h 9 --mines 10 --seed 42
New game: 9x9, 10 mines, seed=42
MineMind — type 'help' for commands.
minemind> show
    0  1  2  3  4  5  6  7  8
 0  ·  ·  ·  ·  ·  ·  ·  ·  ·
 1  ·  ·  ·  ·  ·  ·  ·  ·  ·
 2  ·  ·  ·  ·  ·  ·  ·  ·  ·
 3  ·  ·  ·  ·  ·  ·  ·  ·  ·
 4  ·  ·  ·  ·  ·  ·  ·  ·  ·
 5  ·  ·  ·  ·  ·  ·  ·  ·  ·
 6  ·  ·  ·  ·  ·  ·  ·  ·  ·
 7  ·  ·  ·  ·  ·  ·  ·  ·  ·
 8  ·  ·  ·  ·  ·  ·  ·  ·  ·

minemind> open 3 3
ok
minemind> hint
SAFE: (stub) — frontier/logic solver not implemented in this MVP.
minemind> step
Applied (stub): deterministic step placeholder (no state change).
minemind> auto --guess --limit 100
Auto (stub): 0 steps; guessing disabled in this MVP.
minemind> save run1.json
saved
minemind> quit

# How to play from GitHub quickly

[![Open in GitHub Codespaces](https://github.com/codespaces/badge.svg)](
  https://codespaces.new/Cephalic1378/minemind?quickstart=1
)

or

- Codespaces: Open the repo > Code > Open with Codespaces   
  `pip install -e . && python -m minemind new --w 9 --h 9 --mines 10 --seed 42`
- Local: `git clone … && cd … && pip install -e . && python -m minemind new --w 9 --h 9 --mines 10 --seed 42`

## Performance & Complexity

See **[COMPLEXITY.md](COMPLEXITY.md)** for Big-O analysis of core operations:
- Open, flood, chord
- Frontier build & deterministic rule passes
- Exact enumeration on small components
- Rendering and snapshot I/O

**Enumeration cap (`k_max`)**: This project uses `k_max = 20` for exact solving of frontier components.  
Rationale: `2^20 ≈ 1,048,576` assignments is a practical upper bound in Python with pruning and bitsets for interactive play. Larger components are deferred to heuristics or left to player choice.
