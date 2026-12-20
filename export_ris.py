"""Export the local paper catalog as RIS, BibTeX or a Markdown reading list."""
import argparse
from collections import Counter
from html import escape
from urllib.parse import quote
import json
import re
from pathlib import Path


EVIDENCE = ("title", "abstract", "fulltext")


def matches(paper, years, domain, minimum):
    if years and paper["index_year"] not in years:
        return False
    if domain and domain not in (paper["primary_domain"], *paper["related_domains"]):
        return False
    return EVIDENCE.index(paper["evidence_level"]) >= EVIDENCE.index(minimum)


def format_reference(paper):
    fields = [
        ("TY", "GEN"), ("ID", paper["paper_id"]), ("TI", paper["title"]),
        ("UR", paper["source_url"]),
        ("N1", f'Catalog index year: {paper["index_year"]}. Evidence: {paper["evidence_level"]}.'),
    ]
    domains = dict.fromkeys([paper["primary_domain"], *paper["related_domains"]])
    fields.extend(("KW", domain) for domain in domains)
    lines = [f"{tag}  - {' '.join(value.splitlines())}" for tag, value in fields]
    return "\n".join([*lines, "ER  -", ""])


TEX_ESCAPES = {
    **{ch: "\\" + ch for ch in "#$%&_{}"},
    "\\": r"\textbackslash{}", "~": r"\textasciitilde{}", "^": r"\textasciicircum{}",
}


TEX_SPECIAL = re.compile("[" + re.escape("".join(TEX_ESCAPES)) + "]")


def tex_text(value):
    line = " ".join(value.splitlines())
    return TEX_SPECIAL.sub(lambda match: TEX_ESCAPES[match[0]], line)


def title_match(title, terms):
    folded = title.casefold()
    return all(term in folded for term in terms)


def format_bibtex(paper):
    url = paper["source_url"]
    domains = dict.fromkeys([paper["primary_domain"], *paper["related_domains"]])
    fields = [
        ("title", "{" + tex_text(paper["title"]) + "}"),
        ("url", url),
        ("keywords", tex_text(", ".join(domains))),
        ("note", f'Catalog index year: {paper["index_year"]}. Evidence: {paper["evidence_level"]}.'),
    ]
    arxiv = re.fullmatch(r"https?://arxiv\.org/abs/(\d{4}\.\d{4,5}(?:v\d+)?)", url)
    doi = re.fullmatch(r"https?://doi\.org/(10\.\d{4,9}/[^?#\s]+)", url)
    if arxiv:
        fields += [("archivePrefix", "arXiv"), ("eprint", arxiv.group(1))]
    if doi:
        fields.append(("doi", doi.group(1)))
    lines = [f"  {key} = {{{value}}}" for key, value in fields]
    return "@misc{" + paper["paper_id"] + ",\n" + ",\n".join(lines) + "\n}\n"



DISCUSSIONS = "https://github.com/cloudwallker/vision-graphics-3d-survey/blob/main/"


def chapter(paper):
    return Path(paper["discussion_path"].split("#", 1)[0]).stem


def checklist(papers):
    """Make a portable reading list, preserving the selected paper order."""
    counts = Counter(p["evidence_level"] for p in papers)
    lines = ["# Reading list · 阅读清单", "",
             f"{len(papers)} papers · " + " / ".join(f"{e} {counts[e]}" for e in EVIDENCE), "",
             "Years refer to the catalog index. 年份为目录索引年。", ""]
    for paper in papers:
        title = re.sub(r"([\\\[\]*_~`])", r"\\\1", escape(" ".join(paper["title"].split())))
        note = DISCUSSIONS + quote(paper["discussion_path"], safe="/#")
        source = quote(paper["source_url"], safe=":/?&=#%+@,;-._")
        lines.append(f'- [ ] **{paper["paper_id"]}** [{title}](<{source}>) '
                     f'· {paper["index_year"]} · {paper["evidence_level"]} '
                     f'· [解读 {chapter(paper)}](<{note}>)')
    return "\n".join(lines) + "\n"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("ids", nargs="*", help="catalog IDs in export order (default: entire catalog)")
    parser.add_argument("--output", type=Path, required=True, help="destination .ris, .bib or new .md file")
    parser.add_argument("--index-year", type=int, action="append", help="catalog year (repeat for multiple years)")
    parser.add_argument("--domain", help="exact primary or related domain label from bibliography.json")
    parser.add_argument("--min-evidence", choices=EVIDENCE, default="title", help="minimum evidence level")
    parser.add_argument("--title", action="append", default=[],
                        help="case-insensitive title substring, repeat to require all terms")
    parser.add_argument("--chapter", action="append", default=[],
                        help="chapter number (01) or exact chapter stem, repeat for a union")
    args = parser.parse_args()
    terms = [term.strip().casefold() for term in args.title]
    if "" in terms:
        parser.error("--title cannot be blank")
    if args.domain is not None:
        args.domain = args.domain.strip()
        if not args.domain:
            parser.error("--domain cannot be blank")
    formatter = {".ris": format_reference, ".bib": format_bibtex}.get(args.output.suffix.lower())
    if formatter is None and args.output.suffix.lower() != ".md":
        parser.error("--output must name a .ris, .bib or .md file")
    catalog = json.loads(Path(__file__).with_name("bibliography.json").read_text(encoding="utf-8"))
    chapters = {chapter(p) for p in catalog}
    selected = set()
    for label in args.chapter:
        group = {name for name in chapters if label.strip() in (name, name.split("-", 1)[0])}
        if not group:
            parser.error(f"unknown chapter: {label}")
        selected.update(group)
    if args.ids:
        by_id = {paper["paper_id"].casefold(): paper for paper in catalog}
        keys = dict.fromkeys(item.casefold() for item in args.ids)
        missing = [item for item in keys if item not in by_id]
        if missing:
            parser.error("unknown catalog IDs: " + ", ".join(missing))
        catalog = [by_id[key] for key in keys]
    catalog = [paper for paper in catalog
               if (not selected or chapter(paper) in selected)
               and matches(paper, args.index_year, args.domain, args.min_evidence)
               and (not terms or title_match(paper["title"], terms))]
    if not catalog:
        parser.error("no papers match the selected filters")
    try:
        if formatter is None:
            content = checklist(catalog)
            with args.output.open("x", encoding="utf-8") as stream:
                stream.write(content)
        else:
            references = "\n".join(formatter(paper) for paper in catalog)
            args.output.write_text(references, encoding="utf-8")
    except FileExistsError:
        parser.error("choose a new Markdown file to preserve existing notes")
    except OSError as exc:
        parser.error(f"cannot write export file: {exc}")


if __name__ == "__main__":
    main()
