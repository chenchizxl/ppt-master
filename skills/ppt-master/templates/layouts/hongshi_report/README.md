# Hongshi Report Template

Reusable Hongshi / Red Lion internal report template derived from the fidelity
probe project:

`/Users/cc/code/ppt/ppt-master/projects/hs_company_template_fidelity_ppt169_20260506`

The source project remains unchanged. This directory is the registered global
layout-template wrapper so future PPT Master runs can resolve the template by
name.

## Invocation

Use this template by asking for:

```text
use the hongshi_report template
```

or:

```text
使用 hongshi_report 模板
```

When this template is selected, run in `company-template` mode. Do not treat it
as visual inspiration or silently fall back to free design.

## Files

- `design_spec.md`: reusable template contract and page map.
- `spec_lock.md`: color, typography, chrome, and post-export lock values copied
  from the fidelity project.
- `01_cover.svg`: cover page.
- `02_toc.svg`: directory page.
- `02_chapter.svg`: chapter divider.
- `03_content.svg`: chrome-only content/body page. It preserves the fixed
  top/bottom Hongshi chrome and intentionally leaves the middle body blank for
  each deck's editable content.
- `04_ending.svg`: ending / copyright page.
- `tools/apply_shadow_fixes.py`: project-local DrawingML post-process copied
  from the fidelity project.

## Template Rules

- Directory page red-square digits `1` / `2` / `3` must stay white.
- Cover page title text uses Microsoft YaHei / 微软雅黑, 28-32 pt recommended.
  The reporter/date line uses Microsoft YaHei / 微软雅黑, 14-16 pt recommended.
- The cover right-side meeting photo is the group meeting image; do not replace
  it with a subsidiary-company image unless the user explicitly asks.
- Directory page typography uses Microsoft YaHei / 微软雅黑: main `目 录` title
  44 pt recommended, directory item titles 24-28 pt recommended.
- Chapter divider typography uses Microsoft YaHei / 微软雅黑, with the main
  chapter title 32-36 pt recommended.
- Normal content pages lock only the top and bottom chrome:
  - top red strip, light-red accent, Microsoft YaHei / 微软雅黑 title hierarchy,
    top-right HONGSHI logo;
  - bottom white-to-red gradient footer, with the right-side `01 章节标题`
    chapter-number / chapter-title pattern as one right-aligned text element.
- The middle content region stays flexible and editable. Use text, image-text
  layouts, diagrams, charts, or tables according to the actual page content.
- Recommended middle-body typography: body copy 16-18 pt regular; subheadings
  or table titles 14-16 pt bold; compact table/body small text 12-14 pt
  regular.
- Do not add subtitle, tagline, or extra title-area text unless the user's
  requirements explicitly allow it.
- Inspect chapter/logo-card areas for stray one-digit sample text before
  generating a final deck.

## Export Requirement

The native PPTX exporter does not currently preserve all picture/logo shadows
from SVG filters. After native export, run the template post-process against the
final delivery PPTX:

```bash
python3 <project_path>/templates/tools/apply_shadow_fixes.py <final-pptx>
```

If the template has not been copied into the project, run the library copy:

```bash
python3 skills/ppt-master/templates/layouts/hongshi_report/tools/apply_shadow_fixes.py <final-pptx>
```

The current script is validated against the five-page fidelity slice sequence
(`cover`, `toc`, `chapter`, `content/body`, `ending`). For decks with a
different slide sequence, adapt or replace the project-local post-process before
calling the final deck complete, then verify picture/logo shadows and footer
small-title geometry in the exported PPTX.

## Minimum QA

```bash
python3 skills/ppt-master/scripts/svg_quality_checker.py <project_path>
python3 skills/ppt-master/scripts/finalize_svg.py <project_path>
python3 skills/ppt-master/scripts/svg_to_pptx.py <project_path>
python3 <project_path>/templates/tools/apply_shadow_fixes.py <final-pptx>
```

If speaker notes exist, run `total_md_split.py <project_path>` before
`svg_to_pptx.py`.

Then verify the final PPTX, not an intermediate file:

- native editable DrawingML objects, not whole-slide screenshots;
- expected slide count and page sequence;
- mandatory evidence images by hash and dimensions when possible;
- no forbidden subtitle/tagline text;
- no black one-digit artifact in the chapter logo-card area.
