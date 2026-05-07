---
template_id: hongshi_report
label: Hongshi Report Template
category: brand
summary: For Hongshi / Red Lion internal reports, company progress briefings, APC or production-operation reviews, and fixed company-template decks.
keywords:
  - Hongshi
  - Red Lion
  - 红狮
  - company report
  - fixed template
primary_color: "#C00000"
canvas_format: ppt169
replication_mode: literal_fidelity
use_cases: Hongshi / Red Lion internal reports, company progress briefings, APC or production-operation reviews, fixed company-template decks
design_tone: Strict company-template fidelity, restrained enterprise reporting, editable native PPTX
post_export:
  native_pptx:
    - python3 <project_path>/templates/tools/apply_shadow_fixes.py <final-pptx>
placeholders:
  01_cover: []
  02_toc: []
  02_chapter: []
  03_content: []
  04_ending: []
---

# Hongshi Report Template - Design Specification

> Registered global layout wrapper for the Hongshi / Red Lion report template
> fidelity slice.

## I. Template Overview

| Property | Description |
| --- | --- |
| **Template Name** | `hongshi_report` (`Hongshi Report Template`) |
| **Use Cases** | Hongshi / Red Lion internal reports, company progress briefings, APC or production-operation reviews, fixed company-template decks |
| **Design Tone** | Strict company-template fidelity, restrained enterprise reporting, editable native PPTX |
| **Theme Mode** | Light theme with Hongshi red fixed chrome |
| **Source Project** | `/Users/cc/code/ppt/ppt-master/projects/hs_company_template_fidelity_ppt169_20260506` |

## II. Canvas Specification

| Property | Value |
| --- | --- |
| **Format** | Standard 16:9 |
| **Dimensions** | 1280 x 720 px |
| **viewBox** | `0 0 1280 720` |
| **Source Normalization** | Source template pages were scaled from `1066.67 x 600` to `1280 x 720` by coordinate-level `1.2` scaling |

## III. Color Scheme

| Role | Value | Notes |
| --- | --- | --- |
| **Hongshi Red** | `#C00000` | Primary blocks, cover/footer bands, chapter markers |
| **Soft Red** | `#FF9797` | Secondary accent strips |
| **Light Gray** | `#F2F2F2` | Neutral template accents |
| **White** | `#FFFFFF` | Background and text on red blocks |
| **Black** | `#000000` | Primary body text where the source template uses black |

Directory-page digits inside red number squares must use `#FFFFFF`.

## IV. Typography System

| Level | Usage | Value |
| --- | --- | --- |
| **Primary family** | Main Chinese text | Microsoft YaHei / 微软雅黑 |
| **Title family** | Content page top title chrome | Microsoft YaHei, SimSun, sans-serif |
| **Body family** | Body text | Microsoft YaHei, Calibri, sans-serif |
| **Cover title size** | Cover main title | 28-32 pt target range |
| **Cover meta size** | Cover reporter/date line | 14-16 pt target range |
| **Directory title size** | `目 录` page title | 44 pt target |
| **Directory item title** | TOC entry title | 24-28 pt target range |
| **Chapter divider title** | Chapter page main title | 32-36 pt target range |
| **Content title size** | Normal content page top title | 24-28 pt target range |
| **Body copy size** | Normal middle-body text | 16-18 pt target range |
| **Body subheading / table title** | Middle-body subheading or table title | 14-16 pt target range, bold |
| **Compact table/body text** | Dense body or table cell text | 12-14 pt target range, regular |
| **Footer small title** | Bottom-right `01 章节标题` chapter number + chapter title pattern | Microsoft YaHei, bold, white, right-aligned |

## V. Page Structure

### Cover Page

- Main title uses Microsoft YaHei / 微软雅黑, 28-32 pt recommended.
- Reporter/date metadata uses Microsoft YaHei / 微软雅黑, 14-16 pt recommended.
- The right-side meeting photo is the group meeting image; do not replace it
  with a subsidiary-company image unless explicitly requested.

### Fixed Chrome

Normal content pages preserve only the source template chrome:

- top-left red vertical strip and light-red accent strip;
- top title hierarchy in Microsoft YaHei / 微软雅黑;
- top-right HONGSHI logo;
- bottom white-to-red gradient footer band;
- bottom-right chapter-number / chapter-title text as a single right-aligned
  element such as `01 章节标题`.

### Flexible Body

The reusable `03_content.svg` keeps the middle body blank. Generated decks may
fill that region with free text, image-text compositions, charts, diagrams, or
tables when the actual content needs them. The content remains editable native
SVG/PPTX objects.

## VI. Page Roster

| Page | File | Source fidelity file | Role |
| --- | --- | --- | --- |
| Cover | `01_cover.svg` | `svg_final/01_cover_fidelity.svg` | Opening title page |
| Table of contents | `02_toc.svg` | `svg_final/02_toc_fidelity.svg` | Directory page with white digits on red squares |
| Chapter divider | `02_chapter.svg` | `svg_final/03_chapter_fidelity.svg` | Chapter opening page |
| Content/body | `03_content.svg` | `svg_final/04_table_fidelity.svg` | Chrome-only body page derived from the table sample; middle body intentionally blank |
| Ending | `04_ending.svg` | `svg_final/05_ending_fidelity.svg` | Closing / copyright page |

## VII. Layout Modes

### Company-template mode

This is the default and expected mode for this template. The template is a strict
source of page geometry, chrome, visual identity, export post-processing, and QA
rules. Once `hongshi_report` is selected, do not silently fall back to
approximate/free design.

### Free-design mode

Do not use this template in free-design mode unless the user explicitly says the
Hongshi template is only loose inspiration and template fidelity is not required.

## VIII. Spacing Specification

Use the coordinates already embedded in the SVG files as the source of truth.
When generating additional body pages, derive the top and bottom chrome from
`03_content.svg`; keep the middle body within the visible blank workspace
between the title/header zone and the footer band.

## IX. SVG Technical Constraints

- Keep `viewBox="0 0 1280 720"`.
- Keep text and shapes editable where possible.
- Do not use `foreignObject`, `style`, `class`, `textPath`, `script`,
  `animate*`, `iframe`, `rgba()`, or top-level `<g opacity>`.
- Use raw Unicode for typography when needed and escape XML-reserved characters.
- Run `svg_quality_checker.py` in template mode before registering.

## X. Post-Export Requirement

The native PPTX exporter drops SVG filters on picture elements. After native
export, run:

```bash
python3 <project_path>/templates/tools/apply_shadow_fixes.py <final-pptx>
```

If the template has not been copied into the project, run:

```bash
python3 skills/ppt-master/templates/layouts/hongshi_report/tools/apply_shadow_fixes.py <final-pptx>
```

The copied post-process script writes DrawingML `outerShdw` effects and restores
the slide-4 footer small-title text-box geometry for the validated five-page
fidelity slice. For decks with a different slide sequence, adapt the
project-local script before final delivery and verify shadows/footer geometry
on the final PPTX.

## XI. QA Checklist

- `svg_quality_checker.py <template_dir> --format ppt169 --template-mode` passes.
- `layouts_index.json` contains `hongshi_report`.
- `01_cover`, `02_toc`, `02_chapter`, `03_content`, and `04_ending` are listed
  in the index pages field.
- Directory-page red-square digits remain white.
- Content pages preserve top/bottom chrome while allowing flexible middle-body
  layout.
- Reusable SVG template pages do not contain visible bracketed instructional
  rule text.
- The final PPTX is native editable DrawingML, not whole-slide screenshots.
- QA reports point to the final delivery PPTX, not an intermediate export.
- Required evidence images are verified by hash and dimensions when possible.
- Forbidden subtitle/tagline/title-area text is absent.
- Chapter logo-card areas contain no stray black one-digit artifact.
