# Templates Guide: Use, Derive, and Boundaries

A PPT Master "template" is a **structure + style** preset bundle: a set of page layout SVGs (cover / chapter / TOC / content / ending and their variants), a `design_spec.md` design specification, and matching assets (logos, backgrounds, decorative imagery). It is **not** a PowerPoint Slide Master, and **not** just a color palette — it is a reusable page-skeleton bundle the workflow can invoke directly.

This guide answers three questions:

1. [How do I use an existing template?](#1-use-an-existing-template)
2. [How do I turn someone else's PPT — or my own brand — into a template? (the focus)](#2-derive-a-new-template-the-focus)
3. [What are the limits of templates?](#3-template-boundaries)

---

## 1. Use an existing template

### How to trigger

The workflow has two modes:

- **company-template**: the default / recommended path for company or internal reports. Use it whenever the request names a company, brand, template, reference PPTX/report deck, fixed visual identity, or provides a template project.
- **free-design**: use only when the user explicitly wants creative/free-form design, says no template is needed, or the task has no company/template/brand constraints.

To enter the global template-library flow, give an explicit trigger in chat:

| Trigger type | Example |
|--------------|---------|
| Name a specific template | "use the mckinsey template for this report" |
| Name a style / brand reference | "McKinsey style" / "Google style" / "academic defense look" |
| Ask for a list | "what templates are available?" |

On a global-template hit, the AI reads [`templates/layouts/layouts_index.json`](../skills/ppt-master/templates/layouts/layouts_index.json), copies the matching template's SVGs, `design_spec.md`, optional `README.md` / `spec_lock.md` / `tools/`, and assets into the project's `templates/` directory, then proceeds to the Strategist phase. If the user provides a project-level template directory, the AI reads that project's `design_spec.md`, `spec_lock.md`, `svg_final/*_fidelity.svg`, and local post-processing scripts first, then records the page-type map and fixed chrome regions before generating.

### Template catalog

Full index in [`templates/layouts/README.md`](../skills/ppt-master/templates/layouts/README.md), grouped by Brand / General / Scenario / Government / Special, with primary color and use cases per entry. It covers McKinsey, Google, Anthropic, Hongshi Report, China Merchants Bank, PowerChina, CATARC, government blue/red, medical, psychology, pixel-retro and more.

### Free design vs template

Free design is **not** "no style" — the AI designs a fresh visual system **for that specific deck** based on its content. A template **reuses an already-defined structure and style**. Both involve real design work; the difference is whether the style is improvised or preset. Once a company template project is provided, do not silently fall back to free design or approximate recreation.

> Rule of thumb: clear content direction + strong brand or scenario constraints (consulting reports, government briefings, defenses) → use a template. Essay-like content where atmosphere matters more (magazine, documentary narrative) → free design usually works better.

### Execution lock for company template projects

When the user provides a project-level company template, lock these before generation:

- exact slide count and page sequence
- source template SVG for each page type
- fixed chrome regions and editable content regions
- mandatory evidence image paths; verify hash and dimensions when possible
- whether AI image generation is allowed, and only for which non-evidence illustrations
- forbidden subtitle/tagline/title-area helper text
- final PPTX filename and template-specific post-export command

Hongshi / Red Lion example: use the `hongshi_report` global template, or audit `projects/hs_company_template_fidelity_ppt169_20260506/` directly. Read `design_spec.md`, `spec_lock.md`, `svg_final/01_cover_fidelity.svg`, `svg_final/02_toc_fidelity.svg`, `svg_final/03_chapter_fidelity.svg`, and `svg_final/05_ending_fidelity.svg` before generation; after export run the copied `templates/tools/apply_shadow_fixes.py <final-pptx>` for `hongshi_report`, or the fidelity project's `tools/apply_shadow_fixes.py <final-pptx>` when using the project directly. QA must also confirm TOC/chapter/ending pages were not hand-approximated and that the chapter logo-card area has no stray black `1` sample text.

---

## 2. Derive a new template (the focus)

Turn a PPT you like, a brand guideline, or an existing PPTX file into a PPT Master template. This is the core of this guide.

### Entry point: the `/create-template` workflow

Full spec in [`workflows/create-template.md`](../skills/ppt-master/workflows/create-template.md). This section is the user-facing short version — in your IDE, just say:

```
Please use the /create-template workflow to generate a new template based on the reference materials below.
```

The workflow will then **mandatorily** confirm a template brief with you before doing anything (this gate cannot be skipped).

### Step 1 — Prepare reference material

**Strongly recommended: hand over the original `.pptx` file.** The current PPTX import pipeline achieves near-high-fidelity reconstruction — the workflow uses [`pptx_template_import.py`](../skills/ppt-master/scripts/pptx_template_import.py) to read OOXML directly, extracting theme colors, fonts, master/layout structure, and reusable image assets (including sprite-sheet crop relationships), then hands the package to Template_Designer which rebuilds clean, maintainable SVGs. Covers, chapter dividers, and decoration-heavy pages all reproduce reliably. This is by far the most dependable derivation path today.

You can also design from scratch from a brand guideline: provide a logo, primary color HEX, fonts, tone description, and a few mood references — the AI will design the page skeletons on the spot. This suits brands that don't yet have a finished PPT, only a VI manual.

> **Fallback when no source PPTX exists**: a screenshot set (`cover.png` / `chapter.png` / `content.png` / `closing.png`, ...) still works, but fidelity drops noticeably — decoration, fonts, and layout details all rely on the AI's visual inference. Use `.pptx` whenever you can. Screenshots are better used as annotation alongside a PPTX ("this is the look I want") than as the sole reference.

### Step 2 — The template brief (mandatory confirmation)

The workflow does not silently infer values — before generation it lists these items and waits for your reply:

| Field | Notes |
|-------|-------|
| **Template ID** | Directory / index key. Prefer ASCII slug like `acme_consulting`; non-ASCII names work but must be filesystem-safe |
| **Display name** | Human-readable name for documentation |
| **Category** | One of `brand` / `general` / `scenario` / `government` / `special` |
| **Use cases** | Annual report / consulting / defense / government briefing / ... |
| **Tone summary** | One line, e.g. "modern, restrained, data-driven" |
| **Theme mode** | Light / dark / gradient / ... |
| **Canvas format** | Default `ppt169` (16:9); specify other formats up front |
| **Replication mode** | `standard` (default 5-page roster) / `fidelity` (preserve every distinct layout from a `.pptx` source) — `fidelity` requires a `.pptx` reference |
| **Visual fidelity** | (required when a reference exists) `literal` (reproduce original geometry / decoration / sprite crops as-is) or `adapted` (use reference for tone and structure but allow design evolution). Cover / chapter / ending are usually `literal` |
| **Keywords** | 3–5 tags for index lookup |
| Theme color / design notes / asset list | Optional — can be auto-extracted from the source |

After confirmation the workflow echoes the finalized brief and emits the marker `[TEMPLATE_BRIEF_CONFIRMED]`. Subsequent steps only run after that marker. **This is a hard gate — no brief, no generation.**

> Why so strict? Because a template is a library asset that future projects will reuse. Getting it right once is far cheaper than regenerating after the fact.

### Step 3 — `standard` or `fidelity`?

This is the most easily confused decision when deriving a template.

| | **standard** | **fidelity** |
|---|---|---|
| Output pages | 5 (cover / chapter / TOC / content / ending) | every distinct layout in the source PPTX is preserved |
| Best for | You want "tone + basic skeleton" to generate brand-new decks later | The source PPTX itself is a richly customized layout library and every variant matters |
| Typical use | Building a base brand template | Replicating a 20-variant government briefing layout set |
| Requires PPTX source? | No | **Yes** |
| Decoration complexity | Usually simpler | Must preserve sprite-sheet (cropped image) structure |

**About sprite sheets**: PPTX-exported assets are often a single large image referenced from multiple slides, each cropping a different region via nested `<svg viewBox=...>` wrappers. In `fidelity` mode this nesting must be preserved — you cannot flatten it to a bare `<image>`, or the crop is lost and the page misaligns. The workflow validates this automatically.

### Step 4 — Registration and discovery

After generation, the workflow:

1. Runs [`svg_quality_checker.py`](../skills/ppt-master/scripts/svg_quality_checker.py) (hard gate — no entry without passing)
2. Registers the template ID in [`layouts_index.json`](../skills/ppt-master/templates/layouts/layouts_index.json)
3. Syncs the table in [`templates/layouts/README.md`](../skills/ppt-master/templates/layouts/README.md)

Once registered, any future project can invoke it by saying "use the `<your_template_id>` template".

### What a derived template looks like

```
skills/ppt-master/templates/layouts/<your_template_id>/
├── design_spec.md          # design spec; §VI lists every page
├── 01_cover.svg
├── 02_chapter.svg
├── 02_toc.svg              # optional
├── 03_content.svg
├── 03a_content_two_col.svg # variant in fidelity mode
├── 04_ending.svg
├── logo.png                # brand asset
└── bg_pattern.jpg
```

Page SVGs use a unified placeholder convention (`{{TITLE}}`, `{{CHAPTER_TITLE}}`, `{{PAGE_TITLE}}`, `{{CONTENT_AREA}}`, ...) that the Strategist phase fills with content.

### Project-level customization vs global template

Don't confuse the two:

- **Derive a new template** = enter the global library at `skills/ppt-master/templates/layouts/`, available to all future projects
- **Project-level customization** = edit only the SVGs under `projects/<project>/templates/` for this one deck; not registered, no impact elsewhere

`/create-template` is for the former. For the latter, just edit the SVGs in the project directory directly — no workflow needed.

---

## 3. Template boundaries

Common misconceptions to avoid:

- **A template is not a PowerPoint Slide Master.** PPT Master outputs native DrawingML shapes and does not depend on the PowerPoint master mechanism. The template is an SVG skeleton, translated to PPTX shapes at export time
- **A template is not a "style skin".** It bundles structure (which blocks per page, how information is hierarchized) with style (colors, fonts, decoration). Trying to swap "skin" without structure tends to put the information architecture and the visuals at odds
- **A template does not make content decisions for you.** The Strategist still decides per-page which layout to use and whether to extend a variant. Templates offer candidates, not predetermined results
- **`fidelity` mode is not pixel-perfect copying.** Even with `literal` fidelity, the AI still strips noise and unnecessary repetition — geometry stays, redundancy goes

---

## Related docs

- [`workflows/create-template.md`](../skills/ppt-master/workflows/create-template.md) — full workflow spec (AI-facing)
- [`templates/layouts/README.md`](../skills/ppt-master/templates/layouts/README.md) — current template catalog
- [`references/template-designer.md`](../skills/ppt-master/references/template-designer.md) — Template_Designer role definition and SVG technical constraints
- [FAQ: how do I create a custom template?](./faq.md) — short FAQ version
