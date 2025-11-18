
### `DESIGN.md`
```markdown
# Design (MVP)

- `core/generator.py`: first-click-safe placement + neighbor counts.
- `core/board.py`: grid, open/toggle_flag/chord, zero flood via BFS.
- `render.py`: ASCII printer with headers.
- `cli.py`: simple REPL exposing commands.
- `core/snapshot.py`: JSON save/load.

Future: frontier/rules/solver (currently stubs in `core/`).
