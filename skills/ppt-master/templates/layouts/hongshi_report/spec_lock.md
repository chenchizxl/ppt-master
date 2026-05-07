## template_source
- template_id: hongshi_report
- source_project: /Users/cc/code/ppt/ppt-master/projects/hs_company_template_fidelity_ppt169_20260506
- source_note: copied into the global layout template library so future runs can say `use hongshi_report template`
- source_boundary: keep the source project unchanged; update this library wrapper separately when the reusable template contract changes

## canvas
- viewBox: 0 0 1280 720
- format: PPT 16:9

## colors
- bg: #FFFFFF
- primary: #C00000
- accent: #FF9797
- accent_light: #F2F2F2
- text: #000000
- white: #FFFFFF
- toc_number_on_red: #FFFFFF

## typography
- font_family: Microsoft YaHei, sans-serif
- title_family: Microsoft YaHei, SimSun, sans-serif
- body_family: Microsoft YaHei, Calibri, sans-serif
- emphasis_family: Calibri, Microsoft YaHei, Times New Roman, sans-serif
- body: 20
- title: 42
- subtitle: 24
- cover_title_size_range: 28-32 pt
- cover_meta_size_range: 14-16 pt
- toc_title_size: 44 pt
- toc_item_title_size_range: 24-28 pt
- chapter_title_size_range: 32-36 pt
- content_title_primary: 28
- content_title_secondary: 24
- body_text_size_range: 16-18 pt
- body_subheading_table_title_size_range: 14-16 pt bold
- body_small_table_text_size_range: 12-14 pt regular
- small: 14
- annotation: 13

## content_page_chrome
- top_left_marker: red vertical strip plus light-red accent strip
- top_title_font: Microsoft YaHei / 微软雅黑
- top_title_size_range: 24-28 pt
- top_right_logo: HONGSHI
- bottom_footer: white-to-red gradient band
- bottom_page_number_pattern: 01 章节标题
- bottom_footer_semantic: chapter number + chapter title
- middle_body_rule: flexible blank region; no required table/grid/sample text

## cover_page_rules
- cover_title_font: Microsoft YaHei / 微软雅黑
- cover_title_size_range: 28-32 pt
- cover_meta_font: Microsoft YaHei / 微软雅黑
- cover_meta_size_range: 14-16 pt
- right_photo_rule: use the group meeting image by default; do not replace with a subsidiary-company image unless explicitly requested

## toc_chapter_rules
- toc_title_font: Microsoft YaHei / 微软雅黑
- toc_title_size: 44 pt
- toc_item_title_font: Microsoft YaHei / 微软雅黑
- toc_item_title_size_range: 24-28 pt
- chapter_title_font: Microsoft YaHei / 微软雅黑
- chapter_title_size_range: 32-36 pt

## shadow_rules
- photo_shadow_filter: feDropShadow dx=3.396 dy=3.396 stdDeviation=3.204 flood=#000000 opacity=0.4
- logo_shadow_filter: feDropShadow dx=0.02 dy=0.02 stdDeviation=3.996 flood=#000000 opacity=0.533333
- export_rule: SVG filters preserve source intent and SVG/PDF preview fidelity; current native image export ignores picture filters, so run tools/apply_shadow_fixes.py after native export to write editable DrawingML outerShdw on picture elements. The same postprocess restores slide 4 footer title text-box geometry after export.

## images
- image1: images/assets/image1.png | no-crop
- image2: images/assets/image2.jpeg | no-crop
- image3: images/assets/image3.png | no-crop
- image4: images/assets/image4.png | no-crop
- image5: images/assets/image5.png | no-crop
- image6: images/assets/image6.png | no-crop
- image7: images/assets/image7.png | no-crop
- image8: images/assets/image8.png | no-crop
- image9: images/assets/image9.png | no-crop
- image10: images/assets/image10.jpeg | no-crop
- image10_upscaled: images/assets/image10_upscaled.png | no-crop
- image11: images/assets/image11.png | no-crop

## page_rhythm
- P01: anchor
- P02: dense
- P03: anchor
- P04: dense
- P05: anchor

## directory_page
- number_square_fill: #C00000
- number_text_fill: #FFFFFF
- number_text_rule: digits 1/2/3 on red directory squares must stay white

## content_footer
- source_slide: original slide 7
- footer_small_title_element: single right-aligned text element
- footer_small_title_text: 01 章节标题
- footer_small_title_semantic: chapter number + chapter title
- footer_small_title_style: Microsoft YaHei, bold, white, 24 pt source / 28.8 px normalized
- footer_small_title_svg_anchor: right-aligned at x=1232.556 baseline y=699 px, optically centered in the bottom red footer band
- footer_small_title_export_fix: native exporter estimates this right-aligned text box too narrowly; postprocess final PPTX to aligned x=7764018 y=6366510 cx=3976078 cy=450971 EMU with vertical anchor centered

## forbidden
- Free redesign of source template geometry
- rgba()
- `<style>`, `class`, `<foreignObject>`, `textPath`, `@font-face`, `<animate*>`, `<script>`, `<iframe>`, `<symbol>`+`<use>`
- `<g opacity>` (set opacity on each child element individually)
- HTML named entities in text
