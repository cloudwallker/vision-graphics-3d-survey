# Vision, Graphics and 3D Survey

### Visual perception, scene representations and rendering

**Explore visual perception, 3D reconstruction, scene representations and controllable generation through method explanations, worked equations and source-linked thematic paper notes.**

English | [中文](<README_ZH.md>)

[Review](<%E7%BB%BC%E8%BF%B0.md>) · [Representative research](<%E7%BB%BC%E8%BF%B0.md#representative-research>) · [Reading guide](<%E7%BB%BC%E8%BF%B0.md#reading-guide>) · [Paper catalog](<%E8%AE%BA%E6%96%87%E8%A7%A3%E8%AF%BB/README.md>)

![Literature learning map](<assets/cover.svg>)

*Concept diagram of the review workflow.*

## Start reading

The study documents and thematic paper discussions are written in **Chinese**. This English entry point describes their scope and navigation.

1. Follow the [reading guide](<%E7%BB%BC%E8%BF%B0.md#reading-guide>) for prerequisites and small worked examples.
2. Read the [field review](<%E7%BB%BC%E8%BF%B0.md>) for the research map, methods, equations and limitations.
3. Compare [representative and recent research](<%E7%BB%BC%E8%BF%B0.md#representative-research>), then consult the [catalog](<%E8%AE%BA%E6%96%87%E8%A7%A3%E8%AF%BB/README.md>) and individual thematic paper discussions.

No software installation is required. Markdown equations are intended for a math-capable renderer such as GitHub.

## Contents and evidence

| Material | Purpose |
| --- | --- |
| [Field review](<%E7%BB%BC%E8%BF%B0.md>) | Research questions, methods, formulas and evidence boundaries |
| [Representative research](<%E7%BB%BC%E8%BF%B0.md#representative-research>) | Foundational and recent directions, with source links |
| [Reading guide](<%E7%BB%BC%E8%BF%B0.md#reading-guide>) | General learning stages and verification exercises |
| [Paper catalog](<%E8%AE%BA%E6%96%87%E8%A7%A3%E8%AF%BB/README.md>) | 48 primary-domain papers, 61 cross-domain papers, 0 additional reading references |
| [Bibliography](<bibliography.json>) | Public titles, index years, classifications, evidence levels and source links |

The cards cover 12 full-text-section checks, 66 abstract-level checks, and 31 title-only entries. Full-text entries specify the sections checked; abstract entries summarize reported scope, and title-only entries identify reading leads. Detailed method and result claims require the cited sections and versions.

The verification cutoff is **2026-10-02**. This curated reading review selects papers for research-method learning and continues to evolve. Index years, preprint versions and formal publication dates may differ; paper-level notes state these distinctions. Coverage overlaps with related field repositories, so counts across repositories cannot be added as unique papers.

## Sources and corrections

The reviews are educational summaries with links to original papers and official publication pages. Paper titles and research credit remain with their authors. Original papers can be consulted through the source links. Numerical or theoretical claims should be checked against the cited version and its assumptions. Corrections should identify the paper, version and supporting source.


## Read by research theme

Papers are grouped into chapters; each entry uses its full original title. The discussions are written in Chinese.

- [三维重建与场景表示](<%E8%AE%BA%E6%96%87%E8%A7%A3%E8%AF%BB/01-%E4%B8%89%E7%BB%B4%E9%87%8D%E5%BB%BA%E4%B8%8E%E5%9C%BA%E6%99%AF%E8%A1%A8%E7%A4%BA.md>)（18）
- [视觉语言与多模态感知](<%E8%AE%BA%E6%96%87%E8%A7%A3%E8%AF%BB/02-%E8%A7%86%E8%A7%89%E8%AF%AD%E8%A8%80%E4%B8%8E%E5%A4%9A%E6%A8%A1%E6%80%81%E6%84%9F%E7%9F%A5.md>)（25）
- [图像生成与编辑](<%E8%AE%BA%E6%96%87%E8%A7%A3%E8%AF%BB/03-%E5%9B%BE%E5%83%8F%E7%94%9F%E6%88%90%E4%B8%8E%E7%BC%96%E8%BE%91.md>)（12）
- [视觉识别与密集预测](<%E8%AE%BA%E6%96%87%E8%A7%A3%E8%AF%BB/04-%E8%A7%86%E8%A7%89%E8%AF%86%E5%88%AB%E4%B8%8E%E5%AF%86%E9%9B%86%E9%A2%84%E6%B5%8B.md>)（14）
- [高效视觉架构与学习](<%E8%AE%BA%E6%96%87%E8%A7%A3%E8%AF%BB/05-%E9%AB%98%E6%95%88%E8%A7%86%E8%A7%89%E6%9E%B6%E6%9E%84%E4%B8%8E%E5%AD%A6%E4%B9%A0.md>)（6）
- [视觉交叉应用与评估](<%E8%AE%BA%E6%96%87%E8%A7%A3%E8%AF%BB/06-%E8%A7%86%E8%A7%89%E4%BA%A4%E5%8F%89%E5%BA%94%E7%94%A8%E4%B8%8E%E8%AF%84%E4%BC%B0.md>)（34）

## Export references

Create a UTF-8 RIS file from selected paper IDs in reading order. Omit the IDs to export the entire catalog. Each record includes its title, source link and research domains. The catalog year and evidence level are saved as a note.

```sh
python export_ris.py P004 P010 --output reading.ris
```

To narrow a reading list, repeat `--index-year` for any of several catalog years. `--domain` matches an exact primary or related label in `bibliography.json`. Evidence increases from `title` through `abstract` to `fulltext`. The filters apply together after ID selection and preserve its order. An empty result leaves the destination untouched.

```sh
python export_ris.py --index-year 2026 --min-evidence abstract --domain "视觉、图形与三维场景" --output filtered.ris
```

## BibTeX export

Choose a `.bib` destination to reuse the same IDs, filters and ordering. UTF-8 entries preserve title case, domain keywords and source URLs. Canonical DOI links and numeric arXiv abstract links also supply identifiers. Keys are local to this catalog. Check authors and publication dates at the source before citing. The index year appears only in a note.

```sh
python export_ris.py --output reading.bib --min-evidence fulltext
```

## Find papers by title

```sh
python export_ris.py --title "Mode" --output shortlist.bib
```

Repeat `--title` to require every substring. Matching ignores case and trims the search terms. Combine it with IDs, year, domain or evidence filters for either format. Blank terms and empty selections leave the destination untouched.

## Build a reading checklist

Use `--chapter 01` for **01-三维重建与场景表示**. Repeat it to include other chapters in Markdown, RIS or BibTeX. The chapter numbers match the filenames in the paper catalog. A new Markdown file keeps your chosen order and links each checkbox to the paper and its discussion. Choose a fresh filename for each export to keep your annotations.

```sh
python export_ris.py --chapter 01 --output reading-list.md
```
