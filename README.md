# ML CodeForge Curriculum

Central problem and unit-test repository for the **ML CodeForge** VS Code extension.

## Structure
```text
.
├── index.json          # Master list of problem IDs, titles, ordering, prerequisites, and file paths
├── problems/           # One JSON file per problem (description, math hint, exact I/O types)
│   ├── Q01.json
│   └── ...
└── tests/              # One Python unittest file per problem
    ├── test_Q01.py
    └── ...
```

## How It Works
- On startup (or Refresh), the extension fetches `index.json` to display all problems and their IDs in the sidebar.
- When a user clicks any problem, the extension pulls that problem's `problems/<ID>.json` and `tests/test_<ID>.py` directly from GitHub.
- To **reorder** problems: change the `order` field (or array position) in `index.json`.
- To **edit** a problem or test: edit `problems/<ID>.json` or `tests/test_<ID>.py`.
- To **add** a problem: create `problems/Q11.json` and `tests/test_Q11.py`, then add its entry to `index.json`.
