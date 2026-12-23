#!/usr/bin/env python3
"""Build the chronological and topic indexes from data/papers.json."""
import argparse
import json
import re
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def slug(text):
    return re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")


def entry(p, *, show_alias=False):
    title = p["title"].strip()
    if not title or not p["venue"].strip() or not re.fullmatch(r"\d{4}", p["year"]):
        raise ValueError(f"Incomplete citation for {p['key']}")
    alias = p.get("short_name", "")
    if alias == title and len(title.split()) == 1:
        raise ValueError(f"Check the full paper title for {p['key']}")
    if show_alias and alias and alias.casefold() not in title.casefold():
        title += f" ({alias})"
    status = " · accepted" if p.get("status") == "accepted" else ""
    parts = [f"- `{p['venue']} {p['year']}{status}`", title]
    paper = p.get("paper_url")
    code = p.get("code_url")
    if paper and paper != code:
        label = p.get("link_label", "Paper")
        parts.append(f"[[{label}]]({paper})")
    if code:
        parts.append(f"[[Code]]({code})")
    return " ".join(parts)


def unique(papers):
    """Keep cross-listed works once per list, retaining available code links."""
    result = {}
    for p in papers:
        key = p["key"]
        if not key:
            raise ValueError(f"Missing key for {p['title']}")
        if key in result:
            if any(p[k] != result[key][k] for k in ("title", "year", "venue")):
                raise ValueError(f"Conflicting citation for {key}")
            if not result[key].get("code_url") and p.get("code_url"):
                result[key] = p
        else:
            result[key] = p
    return list(result.values())


def order(p):
    venue = p["venue"]
    return (-int(p["year"]), venue in {"arXiv", "Project", "Software", "Report", "Benchmark"},
            venue.lower(), p["title"].lower())


def topic_links(data, prefix=""):
    links = [f"[{d['name']}]({prefix}#{slug(d['name'])})" for d in data["domains"]]
    links += [f"[Related Surveys]({prefix}#related-surveys)", f"[Foundations]({prefix}#foundations)"]
    return " · ".join(links)


def build_readme(data):
    meta = data["meta"]
    papers = [p for d in data["domains"] for c in d["categories"] for p in c["papers"]]
    years = defaultdict(list)
    for p in unique(papers + data["related_surveys"] + data["foundational_works"]):
        years[p["year"]].append(p)

    lines = [
        '<div align="center">',
        "",
        "# Awesome-Mind2Act",
        "",
        f"### {meta['survey_title']}",
        "",
        "[![Awesome](https://awesome.re/badge.svg)](https://awesome.re)",
        "[![Papers by year](https://img.shields.io/badge/Papers-By%20Year-0088CC?style=flat-square)](#papers)",
        "[![Browse by topic](https://img.shields.io/badge/Browse-By%20Topic-3579B8?style=flat-square)](TOPICS.md)",
        "[![Citation](https://img.shields.io/badge/Cite-BibTeX-398F77?style=flat-square)](#citation)",
        "[![PRs Welcome](https://img.shields.io/badge/PRs-Welcome-D78C30?style=flat-square)](CONTRIBUTING.md)",
        "[![License](https://img.shields.io/badge/License-MIT-526274?style=flat-square)](LICENSE)",
        "",
        "</div>",
        "",
        '<a id="overview"></a>',
        '<p align="center">',
        '  <img src="assets/mind2act-overview.png" width="96%" alt="Mind-Act coordination across Data, Model, Harness, and Evaluation"/>',
        "</p>",
        "",
        '<a id="domains"></a>',
        topic_links(data, "TOPICS.md"),
        "",
        '<a id="papers"></a>',
    ]
    for year in sorted(years, reverse=True):
        lines.extend([f"## {year}", ""])
        lines.extend(entry(p, show_alias=bool(p.get("tags"))) for p in sorted(years[year], key=order))
        lines.append("")
    lines.extend([
        "## Citation",
        "",
        "```bibtex",
        "@unpublished{mind2act2026survey,",
        f"  title  = {{{meta['survey_title'].replace('–', '--')}}},",
        "  author = {{Mind2Act Survey Team}},",
        "  year   = {2026},",
        "  note   = {Manuscript},",
        f"  url    = {{{meta['repo_url']}}}",
        "}",
        "```",
        "",
        "[Contributing](CONTRIBUTING.md) · [License](LICENSE) · [Back to top](#awesome-mind2act)",
        "",
    ])
    return "\n".join(lines)


def build_topics(data):
    lines = ["# Papers by topic", "", "[Browse by year](README.md#papers)", ""]
    for domain in data["domains"]:
        name = domain["name"]
        topics = [f"[{c['name']}](#{slug(name + ' ' + c['name'])})" for c in domain["categories"]]
        lines.append(f"- **[{name}](#{slug(name)})** · " + " · ".join(topics))
    lines.extend(["- [Related Surveys](#related-surveys) · [Foundations](#foundations)", ""])
    for domain in data["domains"]:
        name = domain["name"]
        lines.extend([f"## {name}", ""])
        for c in domain["categories"]:
            lines.extend([f'<a id="{slug(name + " " + c["name"])}"></a>', f"### {c['name']}", ""])
            lines.extend(entry(p, show_alias=True) for p in sorted(unique(c["papers"]), key=order))
            lines.append("")
        lines.extend(["[Back to topics](#papers-by-topic)", ""])
    for heading, group in [("Related Surveys", "related_surveys"), ("Foundations", "foundational_works")]:
        lines.extend([f"## {heading}", ""])
        lines.extend(entry(p) for p in sorted(unique(data[group]), key=order))
        lines.extend(["", "[Back to topics](#papers-by-topic)", ""])
    return "\n".join(lines)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Check both indexes without writing")
    args = parser.parse_args()
    catalog = json.loads((ROOT / "data/papers.json").read_text(encoding="utf-8"))
    for name, content in [("README.md", build_readme(catalog)), ("TOPICS.md", build_topics(catalog))]:
        path = ROOT / name
        if args.check:
            if not path.exists() or path.read_text(encoding="utf-8") != content:
                raise SystemExit(f"{name} is out of date. Run python3 scripts/build_readme.py")
        else:
            path.write_text(content, encoding="utf-8")
