#!/usr/bin/env python3
"""Render the Awesome-Mind2Act reading list from data/papers.json."""
import argparse
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA_PATH = ROOT / "data" / "papers.json"
README_PATH = ROOT / "README.md"


def slug(text):
    return re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")


def cell(text):
    return text.strip().replace("\n", " ").replace("|", r"\|")


def link(label, url):
    return f"[{label}]({url})" if url else label


def paper_link(paper, show_short=True):
    title = cell(paper["title"])
    short = cell(paper.get("short_name", ""))
    if show_short and short:
        if title.lower().startswith(short.lower()):
            title = f"**{title[:len(short)]}**{title[len(short):]}"
        else:
            title = f"**{short}** · {title}"
    return link(title, paper.get("paper_url"))


def publication(paper):
    venue = paper.get("venue", "")
    if venue.startswith("arXiv:"):
        venue = "arXiv"
    if venue.endswith("..."):
        venue = ""
    return " ".join(filter(None, [venue, str(paper.get("year") or "")]))


def paper_table(papers, *, foundations=False):
    has_code = any(p.get("code_url") for p in papers)
    columns = ["Paper"] if foundations else ["Paper", "Focus"]
    if has_code:
        columns.append("Code")
    alignment = [":---:" if col == "Code" else ":---" for col in columns]
    lines = ["| " + " | ".join(row) + " |" for row in (columns, alignment)]
    for p in sorted(papers, key=lambda p: str(p.get("year") or ""), reverse=True):
        paper = paper_link(p, show_short=not foundations)
        venue = cell(publication(p))
        row = [f"{paper} *({venue})*" if venue else paper]
        if not foundations:
            row.append(", ".join(p.get("tags", [])))
        if has_code:
            code = p.get("code_url")
            row.append(link("Code", code) if code else "")
        lines.append("| " + " | ".join(row) + " |")
    return lines


def build_readme():
    data = json.loads(DATA_PATH.read_text(encoding="utf-8"))
    meta = data["meta"]
    bench = meta["companion_benchmark"]
    title = meta["survey_title"].replace("–", "-")
    lines = [
        "# Awesome-Mind2Act [![Awesome](https://awesome.re/badge.svg)](https://awesome.re)",
        "",
        f"Papers and code for *{title}*.",
        "",
        f"[{bench['name']}]({bench['url']}) · [Related surveys](#related-surveys) · "
        "[Foundations](#foundations) · [BibTeX](#citation) · [Contribute](CONTRIBUTING.md)",
        "",
        '<a id="domains"></a>',
        "",
        "| Domain | Topics |",
        "| :--- | :--- |",
    ]
    for domain in data["domains"]:
        name = domain["name"]
        topics = [link(c["name"], "#" + slug(name + " " + c["name"])) for c in domain["categories"]]
        lines.append(f"| **[{name}](#{slug(name)})** | {' · '.join(topics)} |")

    lines.extend([
        "",
        '<a id="overview"></a>',
        '<a id="literature-landscape"></a>',
        "<details>",
        "<summary>Survey overview and figures</summary>",
        "",
        "**Mind** selects an operation. **Act** carries it out. **Mind2Act** links the decision "
        "to the motion and the observed outcome to the next decision. **Shared** marks infrastructure.",
        "",
        "![Mind-Act coordination and the four domains](assets/mind2act-overview.png)",
        "",
        "![Approaches to robotic manipulation](assets/mind2act-paradigms.png)",
        "",
        "![Mind2Act Evidence Ladder. L4 is a proposed test of how available corrections affect the first move.](assets/evaluation-ladder.png)",
        "",
        "L3 asks whether different outcomes of the same action change the next decision. "
        "The proposed L4 test asks whether the corrections available later change the first move.",
        "",
        "[Taxonomy](assets/mind2act-taxonomy.png) · [Literature growth in the survey sample](assets/mind2act-growth.png)",
        "",
        "</details>",
        "",
    ])

    for i, domain in enumerate(data["domains"], 1):
        name = domain["name"]
        # Keep links from the original numbered contents working.
        lines.extend([f'<a id="{i}-{slug(name)}"></a>', f"## {name}", ""])
        for j, category in enumerate(domain["categories"], 1):
            topic = category["name"]
            old_slug = re.sub(r"[^a-z0-9 -]", "", topic.lower()).replace(" ", "-")
            lines.extend([
                f'<a id="{i}{j}-{old_slug}"></a>',
                f'<a id="{slug(name + " " + topic)}"></a>',
                f"### {topic}",
                "",
                *paper_table(category["papers"]),
                "",
            ])
        lines.extend(["[Back to topics](#domains)", ""])

    lines.extend([
        "## Related Surveys",
        "",
        "| Year | Survey | Central question |",
        "| :---: | :--- | :--- |",
    ])
    for survey in sorted(data["related_surveys"], key=lambda p: p["year"], reverse=True):
        lines.append(f"| {survey['year']} | {paper_link(survey)} | {cell(survey['question'])} |")

    lines.extend([
        "",
        '<a id="5-foundational-manipulation-classics"></a>',
        "## Foundations",
        "",
        *paper_table(data["foundational_works"], foundations=True),
        "",
        "[Back to topics](#domains)",
        "",
        "## Citation",
        "",
        "```bibtex",
        "@unpublished{mind2act2026survey,",
        f"  title  = {{{title}}},",
        "  author = {{Mind2Act Survey Team}},",
        "  year   = {2026},",
        "  note   = {Manuscript},",
        f"  url    = {{{meta['repo_url']}}}",
        "}",
        "```",
        "",
        f"[{bench['name']} BibTeX]({bench['url'].replace('/abs/', '/bibtex/')})",
        "",
        "## Contributing",
        "",
        "See the [contribution guide](CONTRIBUTING.md) to add a paper or update a link.",
        "",
        "## License",
        "",
        "[MIT](LICENSE)",
        "",
    ])
    return "\n".join(lines)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Check README.md without rewriting it")
    args = parser.parse_args()
    content = build_readme()
    if args.check:
        if README_PATH.read_text(encoding="utf-8") != content:
            raise SystemExit("README.md is out of date. Run python3 scripts/build_readme.py")
    else:
        README_PATH.write_text(content, encoding="utf-8")
