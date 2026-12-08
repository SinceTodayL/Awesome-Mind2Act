# Contributing to Awesome-Mind2Act

Contributions adding new or missing research papers, benchmarks, code repositories, or metadata fixes are very welcome.

## How to Add a Paper

1. Fork this repository and create a new branch.
2. Edit [`data/papers.json`](data/papers.json) and add your entry under the appropriate domain and category (`Data`, `Model`, `Harness`, or `Evaluation`):
   ```json
   {
     "key": "author2026shortname",
     "short_name": "ShortName",
     "title": "Full Paper Title",
     "year": "2026",
     "venue": "arXiv:26xx.xxxxx",
     "tags": ["Mind", "Act", "Mind2Act"],
     "subgroup": "Subgroup Name",
     "paper_url": "https://arxiv.org/abs/26xx.xxxxx",
     "code_url": "https://github.com/org/repo"
   }
   ```
3. Regenerate `README.md`:
   ```bash
   python3 scripts/build_readme.py
   ```
4. Open a pull request describing the paper and its capability tags (`Mind`, `Act`, `Mind2Act`, or `Shared`).

## Capability Tag Guidelines

- **Mind**: Task understanding, task-state maintenance, planning, or high-level decision-making.
- **Act**: Physically feasible execution under geometric, contact, dynamic, and timing constraints.
- **Mind2Act**: Explicit or learned closed-loop coordination connecting task intent to execution and physical outcomes to subsequent decisions.
- **Shared**: Cross-cutting infrastructure (simulators, middleware, serving systems).
