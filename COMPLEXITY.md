# COMPLEXITY

This document summarizes time/space complexity for core MineMind operations and explains the `k_max` bound used for exact enumeration on small frontier components.

---

## Grid / Notation

- Board size: `W × H`, `N = W·H`
- Mines: `M`
- Adjacency is constant-degree (≤8 neighbors)
- Frontier = set of opened numbered cells that touch at least one unknown
- `U` = count of unknown (hidden, unflagged) cells adjacent to the frontier
- A *component* = connected subgraph of the frontier+unknowns (independent from the others)
- `k` = number of unknowns in a single component

---

## Core operations

### 1) First-click-safe generation
- **What**: place `M` mines excluding the first click (and neighbors); compute adjacency counts.
- **Time**: `Θ(N + M)` (scan, sample, update ≤8 neighbors per mine)
- **Space**: `Θ(N)` (`is_mine`, `adj_count`)

### 2) `open(x,y)` (single cell open)
- **Numbered cell**: `Θ(1)`
- **If zero-region flood**: see Flood below
- **Space**: `O(1)`

### 3) Zero-region flood (BFS)
- **What**: when opening a `0`, reveal contiguous zero area and its rim.
- **Time**: `Θ(A)` where `A` is the number of cells revealed in that flood
- **Space**: `Θ(A)` queue in the worst burst

### 4) `flag` / `toggle_flag`
- **Time**: `Θ(1)`  
- **Space**: `O(1)`

### 5) `chord(x,y)` (open neighbors when flags == number)
- **Time**: `Θ(d)` with `d ≤ 8` neighbors (+ flood cost if zeros open)
- **Space**: `O(1)`

---

## Frontier & Rules (solver-oriented)

> In the MVP these are stubs; below is the intended cost once implemented.

### 6) Build frontier
- **What**: collect numbered open cells that touch any unknown; map each to its unknown neighbors.
- **Time**: `Θ(F + U)` where `F` is #frontier numbers, `U` unknowns adjacent to frontier
- **Space**: `Θ(F + U)` (adjacency sets/bitsets)

### 7) One pass of deterministic rules
Rules:
- **Singles**: remaining mines = 0 → all neighbors safe
- **Fulls**: remaining mines = #unknowns → all neighbors mines
- **Subset**: if `A ⊆ B`:
  - `rem(A) == rem(B)` ⇒ `B \ A` are safe
  - `rem(B) - rem(A) == |B \ A|` ⇒ `B \ A` are mines

**Time**:
- Singles/Fulls: `Θ(F)`
- Subset (naïve): `Θ(F² · c)`; with small bitsets (`≤8` neighbors) `c ≈ O(1)`

**Space**: `Θ(F + U)`; `O(1)` extra per pass

> Iterate until no change. If each pass opens/flags ≥1 cell, total passes ≤ `O(U)`.

---

## Exact enumeration (per component)

- **What**: for a small component of `k` unknowns with `r` constraints, backtrack all satisfying assignments to deduce forced safe/mines or probabilities.
- **Worst-case time**: `Θ(2^k · r)` (with pruning)
- **Space**: `Θ(k + r)` recursion/bitsets

**Componentization**: if the global frontier splits into components `k₁, k₂, …`, the work is `Σ 2^{kᵢ}` instead of `2^{Σ kᵢ}`.

---

## `k_max` choice (why 20)

- `2^20 ≈ 1,048,576` assignments is feasible in Python with pruning and bitsets within interactive time (hundreds of ms to a few seconds).
- Above ~20–22 the exponential cost becomes noticeable and hurts REPL responsiveness.
- Real frontiers typically split into smaller components, so `k_max = 20` balances solvability and interactivity.

**Guidance**:
- With efficient bitsets + pruning you may try `k_max = 22`.
- With plainer data structures, prefer `k_max = 18–20`.

---

## Rendering & I/O

- **Render board**: `Θ(N)` to print the grid
- **Save/Load snapshot (JSON)**: `Θ(N)` serialize/parse, space `Θ(N)`

---

## Amortized notes

- Across a full game, each cell is revealed at most once → total flood/chord work `Θ(N)`.
- Deterministic rules that make progress cap passes by `O(U)`.
- Exact enumeration only for components with `k ≤ k_max`.

---

## Summary

| Operation                      | Time                      | Space     |
|-------------------------------|---------------------------|-----------|
| First-click-safe generation   | Θ(N + M)                  | Θ(N)      |
| Open numbered cell            | Θ(1)                      | O(1)      |
| Zero-region flood (BFS)       | Θ(A) per flood            | Θ(A)      |
| Flag / Toggle                 | Θ(1)                      | O(1)      |
| Chord                         | Θ(1) neighbors (+ flood)  | O(1)      |
| Build frontier                | Θ(F + U)                  | Θ(F + U)  |
| Rules pass (Singles/Fulls)    | Θ(F)                      | O(1)      |
| Subset rules (naïve)          | Θ(F²) small-const         | O(1)      |
| Exact enumeration (component) | Θ(2^k · r)                | Θ(k + r)  |
| Render                        | Θ(N)                      | O(1)      |
| Save/Load snapshot            | Θ(N)                      | Θ(N)      |

**Default:** `k_max = 20`.
