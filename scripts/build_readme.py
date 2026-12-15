#!/usr/bin/env python3
"""Generate README.md for Awesome-Mind2Act from data/papers.json."""
import json
import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parent.parent
DATA_PATH = ROOT / "data" / "papers.json"
README_PATH = ROOT / "README.md"

TAG_MAP = {
    "Mind": "🧠 Mind",
    "Act": "✋ Act",
    "Mind2Act": "🔄 Mind2Act",
    "Shared": "🖥️ Shared",
}

DOMAIN_DESCRIPTIONS = {
    "Data": "Trajectory and intervention collection, synthetic scene, demonstration, and world-model generation, and structured annotation with mixture supervision.",
    "Model": "Architectures and state/action representations, demonstration/outcome training and adaptation, and real-time inference and rollout selection.",
    "Harness": "Capability orchestration and skill contracts, external state tracking with monitoring and recovery, and runtime serving systems.",
    "Evaluation": "Capability coverage suites, dynamic and counterfactual protocols, and progress/recovery metrics anchored by the Mind2Act Evidence Ladder.",
}


def slugify(text: str) -> str:
    s = text.lower().strip()
    s = re.sub(r"[^a-z0-9\s-]", "", s)
    s = s.replace(" ", "-")
    return s


def esc_md(text: str) -> str:
    return text.replace("|", "\\|").replace("\n", " ").strip()


def format_tags(tags: list[str]) -> str:
    if not tags:
        return "—"
    return " · ".join(TAG_MAP.get(t, t) for t in tags)


def format_links(paper_url: str, code_url: str) -> str:
    parts = []
    if paper_url:
        parts.append(f"[Paper]({paper_url})")
    if code_url:
        parts.append(f"[Code]({code_url})")
    return " · ".join(parts) if parts else "—"


def format_work_cell(p: dict) -> str:
    short = esc_md(p.get("short_name", ""))
    title = esc_md(p.get("title", ""))
    venue = esc_md(p.get("venue", ""))
    venue_suffix = f" *({venue})*" if venue else ""
    if title and title.lower() != short.lower() and not title.lower().startswith(short.lower() + ":"):
        return f"**{short}** — {title}{venue_suffix}".replace(" — ", ": ")
    if title:
        return f"**{title}**{venue_suffix}"
    return f"**{short}**{venue_suffix}"


def build_readme() -> str:
    data = json.loads(DATA_PATH.read_text(encoding="utf-8"))
    meta = data["meta"]
    total_papers = meta["total_unique_papers"]
    updated = meta["updated"]
    bench = meta["companion_benchmark"]

    lines: list[str] = []

    # Hero Header
    lines.extend([
        '<div align="center">',
        "",
        "# Awesome-Mind2Act",
        "",
        "### From Intent to Outcome: A Survey of Mind–Act Coordination in Robotic Manipulation",
        "",
        "[![Awesome](https://awesome.re/badge.svg)](https://awesome.re)",
        f"[![Papers](https://img.shields.io/badge/Papers-{total_papers}+-0088CC?style=flat-square)](#domains)",
        "[![Taxonomy](https://img.shields.io/badge/Taxonomy-4%20Domains%20%C2%B7%2012%20Categories-3579B8?style=flat-square)](#overview)",
        f"[![Benchmark](https://img.shields.io/badge/Benchmark-Mind2Act%20World-398F77?style=flat-square)]({bench['url']})",
        "[![PRs Welcome](https://img.shields.io/badge/PRs-Welcome-D78C30?style=flat-square)](CONTRIBUTING.md)",
        "[![License](https://img.shields.io/badge/License-MIT-526274?style=flat-square)](LICENSE)",
        "",
        f"A curated, structured reading list covering **{total_papers}+ works** (1971–2026) on **Mind** (embodied reasoning), **Act** (physical execution), and **Mind–Act coordination** (closed-loop intent grounding and outcome-driven revision) in robotic manipulation.",
        "",
        f"*Last updated: {updated}*",
        "",
        "</div>",
        "",
        '<p align="center">',
        '  <img src="assets/mind2act-overview.png" width="96%" alt="Closed-loop capability framework and four-domain, twelve-category taxonomy of Mind-Act coordination"/>',
        "</p>",
        "",
        "---",
        "",
    ])

    # Contents
    lines.extend([
        "## Table of Contents",
        "",
        "- [Overview & Five Operational Findings](#overview)",
        "- [Paradigms, Taxonomy & Corpus Growth](#literature-landscape)",
        f"- [Related Surveys ({len(data['related_surveys'])})](#related-surveys)",
    ])
    for idx, dom in enumerate(data["domains"], 1):
        dname = dom["name"]
        dcount = sum(len(c["papers"]) for c in dom["categories"])
        d_anchor = slugify(f"{idx}. {dname}")
        lines.append(f"- [{idx}. {dname} ({dcount})](#{d_anchor})")
        for cidx, cat in enumerate(dom["categories"], 1):
            cname = cat["name"]
            c_anchor = slugify(f"{idx}.{cidx} {cname}")
            lines.append(f"  - [{idx}.{cidx} {cname} ({len(cat['papers'])})](#{c_anchor})")
    lines.extend([
        f"- [5. Foundational Manipulation Classics ({len(data['foundational_works'])})](#5-foundational-manipulation-classics)",
        "- [Citation](#citation)",
        "- [Contributing](#contributing)",
        "",
        "---",
        "",
    ])

    # Overview & Five Operational Findings
    lines.extend([
        '<a id="overview"></a>',
        "## Overview & Five Operational Findings",
        "",
        "Robotic manipulation requires turning task intent into physically feasible actions and revising subsequent decisions from realized physical outcomes. We analyze the field along **three functional capabilities** across **four lifecycle domains (Data, Model, Harness, Evaluation)** and **twelve categories**:",
        "",
        "| Capability Tag | Scope |",
        "| :--- | :--- |",
        "| 🧠 **Mind** | Embodied reasoning that interprets goals, tracks task history, and selects operations |",
        "| ✋ **Act** | Physical execution under geometric, contact, precision, and timing constraints |",
        "| 🔄 **Mind2Act** | Closed-loop coordination grounding intent into feasible actions and updating decisions from realized physical outcomes |",
        "| 🖥️ **Shared** | Cross-cutting simulation, middleware, or serving infrastructure supporting multiple capabilities |",
        "",
        "### Five Operational Findings on Mind–Act Coordination",
        "",
        "1. **Verify coordination across every capability boundary:** Whether a system separates reasoning from control across a dual-system interface or fuses them inside one policy, verification must test where intent constrains motion and physical outcomes revise decisions.",
        "2. **Match isolated and composed tasks to test transfer:** Because large robot corpora rarely align episode instructions with subgoal structure, verifying whether stronger reasoners or controllers transfer to composed execution requires paired isolated and composed benchmarks.",
        "3. **Confirm outcome dependence through counterfactual intervention:** Querying a policy on updated observations establishes input access, whereas confirming closed-loop dependence requires showing that alternative physical outcomes after a shared action yield distinct, state-appropriate next decisions (the **Mind2Act Evidence Ladder**).",
        "4. **Ground progress and recovery in physical world state:** Task completion holds when physical goal conditions persist after release, and effective recovery restores feasible continuation while preserving prior work and returning failure traces to supervision.",
        "5. **Deliver fresher observations to executed actions:** Faster model inference strengthens closed-loop control when chunk consistency, adaptive horizons, and asynchronous scheduling ensure outgoing commands reflect fresher physical observations.",
        "",
        "---",
        "",
        '<a id="literature-landscape"></a>',
        "## Paradigms, Taxonomy & Corpus Growth",
        "",
        "### Four Manipulation Paradigms in the Closed Loop",
        "",
        '<p align="center">',
        '  <img src="assets/mind2act-paradigms.png" width="96%" alt="Four Manipulation Paradigms Positioned in the Closed Loop"/>',
        "</p>",
        "",
        "### Four-Domain, Twelve-Category Taxonomy",
        "",
        '<p align="center">',
        '  <img src="assets/mind2act-taxonomy.png" width="96%" alt="Mind2Act Four-Domain Twelve-Category Taxonomy Tree"/>',
        "</p>",
        "",
        "### Corpus Growth & Paradigm Trends (2020–2026)",
        "",
        '<p align="center">',
        '  <img src="assets/mind2act-growth.png" width="92%" alt="Annual Corpus Composition and Paradigm Trends 2020-2026"/>',
        "</p>",
        "",
        "---",
        "",
    ])

    # Related Surveys
    lines.extend([
        "## Related Surveys",
        "",
        "| Year | Survey | Central Question | Links |",
        "| :---: | :--- | :--- | :---: |",
    ])
    for s in sorted(data["related_surveys"], key=lambda x: x.get("year") or "0000", reverse=True):
        yr = s.get("year", "") or "—"
        name = f"**{esc_md(s['short_name'])}**: {esc_md(s['title'])}"
        q = esc_md(s.get("question", ""))
        lnk = format_links(s.get("paper_url", ""), "")
        lines.append(f"| {yr} | {name} | {q} | {lnk} |")
    lines.extend(["", "---", "", '<a id="domains"></a>'])

    # 4 Domains x 17 Categories
    for idx, dom in enumerate(data["domains"], 1):
        dname = dom["name"]
        lines.extend([
            f"## {idx}. {dname}",
            "",
            DOMAIN_DESCRIPTIONS.get(dname, ""),
            "",
        ])
        for cidx, cat in enumerate(dom["categories"], 1):
            cname = cat["name"]
            papers = cat["papers"]
            lines.extend([
                f"### {idx}.{cidx} {cname}",
                "",
                "| Year | Work & Title | Focus | Links |",
                "| :---: | :--- | :--- | :---: |",
            ])
            for p in papers:
                yr = p.get("year", "") or "—"
                wcell = format_work_cell(p)
                tcell = format_tags(p.get("tags", []))
                lcell = format_links(p.get("paper_url", ""), p.get("code_url", ""))
                lines.append(f"| {yr} | {wcell} | {tcell} | {lcell} |")
            lines.append("")
        lines.extend(["---", ""])

    # Section 5: Foundational Classics from Evolution
    lines.extend([
        "## 5. Foundational Manipulation Classics",
        "",
        "Classical planning, control, visuomotor policy learning, and world-model milestones traced in Section 2 (*Background and Evolution of Manipulation Paradigms*).",
        "",
        "<details>",
        f"<summary><strong>Expand {len(data['foundational_works'])} foundational and historical works</strong></summary>",
        "",
        "| Year | Paper | Venue | Links |",
        "| :---: | :--- | :--- | :---: |",
    ])
    for f_w in data["foundational_works"]:
        yr = f_w.get("year", "") or "—"
        title = esc_md(f_w.get("title", ""))
        venue = esc_md(f_w.get("venue", "")) or "—"
        lnk = format_links(f_w.get("paper_url", ""), f_w.get("code_url", ""))
        lines.append(f"| {yr} | **{title}** | {venue} | {lnk} |")
    lines.extend([
        "",
        "</details>",
        "",
        "---",
        "",
    ])

    # Citation & Contributing
    lines.extend([
        "## Citation",
        "",
        "If you find this survey or paper list useful in your research, please consider citing our work and companion benchmark:",
        "",
        "```bibtex",
        "@article{mind2act2026survey,",
        "  title   = {From Intent to Outcome: A Survey of Mind--Act Coordination in Robotic Manipulation},",
        "  author  = {Mind2Act Survey Team},",
        "  year    = {2026},",
        "  note    = {ACM Computing Surveys manuscript; companion repository: https://github.com/SinceTodayL/Awesome-Mind2Act}",
        "}",
        "",
        "@misc{huang2026mind2actworld,",
        "  title         = {Mind2Act World: Benchmarking Closed-Loop Mind--Act Coordination in Robotic Manipulation},",
        "  author        = {Mind2Act World Team},",
        "  year          = {2026},",
        "  eprint        = {2611.26444},",
        "  archivePrefix = {arXiv},",
        "  url           = {https://arxiv.org/abs/2611.26444}",
        "}",
        "```",
        "",
        "## Contributing",
        "",
        "We welcome pull requests and issues adding missing or newly released works on VLA models, world-action models, embodied harnesses, manipulation data, and closed-loop evaluation. Please see [CONTRIBUTING.md](CONTRIBUTING.md) for instructions on updating `data/papers.json` and regenerating `README.md`.",
        "",
        "## License",
        "",
        "This repository is released under the [MIT License](LICENSE).",
        "",
    ])

    return "\n".join(lines)


if __name__ == "__main__":
    content = build_readme()
    README_PATH.write_text(content, encoding="utf-8")
    print(f"Generated {README_PATH} ({len(content.splitlines())} lines, {len(content)//1024} KB)")
