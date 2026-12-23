# Contributing to Awesome-Mind2Act

Edit [data/papers.json](data/papers.json) and regenerate both reading lists.

## Add or update a paper

1. Search for the full title or identifier. Reuse the same key in every relevant category.
2. Copy the full title from the publication. Put the acronym in `short_name`.
3. Use the conference name and event year, or the journal and publication year. Identify workshops explicitly. For accepted papers awaiting publication, set `status` to `accepted` and include a supporting `venue_url`. Use `arXiv` and the preprint year when no venue is confirmed.
4. Link to the paper in `paper_url`. Keep a previous link in `original_url` when replacing it. Leave `code_url` empty if unavailable.

```json
{
  "key": "huang2023voxposer",
  "short_name": "VoxPoser",
  "title": "VoxPoser: Composable 3D Value Maps for Robotic Manipulation with Language Models",
  "year": "2023",
  "venue": "CoRL",
  "tags": ["Mind", "Act"],
  "subgroup": "Task grounding",
  "paper_url": "https://proceedings.mlr.press/v229/huang23b.html",
  "code_url": "https://github.com/huangwl18/VoxPoser"
}
```

## Capability tags

- **Mind** covers task understanding, state tracking, and planning.
- **Act** covers physical execution and control.
- **Mind2Act** connects decisions to actions and physical outcomes to subsequent decisions.
- **Shared** covers simulators, middleware, and serving systems.

## Regenerate the indexes

```bash
python3 scripts/build_readme.py
python3 scripts/build_readme.py --check
```

Include the updated catalog, [year index](README.md), and [topic index](TOPICS.md) in your pull request.
