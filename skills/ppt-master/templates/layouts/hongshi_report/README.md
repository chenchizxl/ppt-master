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
- `03_content.svg`: table-heavy content sample. It demonstrates one allowed
  body layout; it is not the required middle-body structure for normal content
  pages.
- `04_ending.svg`: ending / copyright page.
- `tools/apply_shadow_fixes.py`: project-local DrawingML post-process copied
  from the fidelity project.

## Template Rules

- Directory page red-square digits `1` / `2` / `3` must stay white.
- Normal content pages lock only the top and bottom chrome:
  - top red strip, light-red accent, Microsoft YaHei / 微软雅黑 title hierarchy,
    top-right HONGSHI logo;
  - bottom white-to-red gradient footer, with the right-side `01 XXXXXX`
    page-number / small-title pattern as one right-aligned text element.
- The middle content region stays flexible and editable. Use text, image-text
  layouts, diagrams, charts, or tables according to the actual page content.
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
(`cover`, `toc`, `chapter`, `content/table sample`, `ending`). For decks with a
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
