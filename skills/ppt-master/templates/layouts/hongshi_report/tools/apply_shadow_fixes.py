#!/usr/bin/env python3
"""Apply project-local PPTX fixes to the fidelity PPTX.

The native SVG exporter currently preserves filters on shapes, but not on
picture elements. This post-process restores the source-template picture/logo
outer shadows and the slide 4 footer title text box geometry for the five-slide
fidelity slice without rasterizing slides.
"""

from __future__ import annotations

import argparse
import tempfile
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile
import xml.etree.ElementTree as ET


NS = {
    "a": "http://schemas.openxmlformats.org/drawingml/2006/main",
    "p": "http://schemas.openxmlformats.org/presentationml/2006/main",
    "r": "http://schemas.openxmlformats.org/officeDocument/2006/relationships",
}

for prefix, uri in NS.items():
    ET.register_namespace(prefix, uri)


SHADOW_XML = {
    "photo": (
        '<a:effectLst xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main">'
        '<a:outerShdw blurRad="50800" dist="38100" dir="2700000" algn="tl" rotWithShape="0">'
        '<a:prstClr val="black"><a:alpha val="40000"/></a:prstClr>'
        '</a:outerShdw>'
        '</a:effectLst>'
    ),
    "logo": (
        '<a:effectLst xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main">'
        '<a:outerShdw blurRad="63500" sx="102000" sy="102000" algn="ctr" rotWithShape="0">'
        '<a:prstClr val="black"><a:alpha val="40000"/></a:prstClr>'
        '</a:outerShdw>'
        '</a:effectLst>'
    ),
}


# Picture sequence per generated slide. None means the source picture has no
# target shadow in the original template slice.
PIC_SHADOWS = {
    1: ["photo", "logo"],
    2: [None, "photo"],
    3: ["photo", "logo"],
    4: ["logo"],
    5: [None, "photo"],
}


FOOTER_TEXT_BOXES = {
    # Source slide 7 footer title box, scaled from 10 x 5.625 in to 13.333 x 7.5 in.
    4: {
        "text": "01 章节标题",
        "x": 7764018,
        "y": 6366510,
        "cx": 3976078,
        "cy": 450971,
    },
}


def _effect_element(kind: str) -> ET.Element:
    return ET.fromstring(SHADOW_XML[kind])


def _patch_footer_text_box(root: ET.Element, slide_number: int) -> int:
    target = FOOTER_TEXT_BOXES.get(slide_number)
    if not target:
        return 0

    for shape in root.findall(".//p:sp", NS):
        text = "".join(node.text or "" for node in shape.findall(".//a:t", NS)).strip()
        if text != target["text"]:
            continue

        xfrm = shape.find("p:spPr/a:xfrm", NS)
        if xfrm is None:
            continue
        off = xfrm.find("a:off", NS)
        ext = xfrm.find("a:ext", NS)
        if off is None or ext is None:
            continue

        off.set("x", str(target["x"]))
        off.set("y", str(target["y"]))
        ext.set("cx", str(target["cx"]))
        ext.set("cy", str(target["cy"]))

        body_pr = shape.find("p:txBody/a:bodyPr", NS)
        if body_pr is not None:
            body_pr.set("wrap", "none")
            body_pr.set("anchor", "ctr")
            body_pr.set("lIns", "0")
            body_pr.set("tIns", "0")
            body_pr.set("rIns", "0")
            body_pr.set("bIns", "0")

        p_pr = shape.find("p:txBody/a:p/a:pPr", NS)
        if p_pr is not None:
            p_pr.set("algn", "r")
        return 1

    return 0


def _patch_slide(xml_bytes: bytes, slide_number: int) -> tuple[bytes, int]:
    root = ET.fromstring(xml_bytes)
    pics = root.findall(".//p:pic", NS)
    shadow_plan = PIC_SHADOWS.get(slide_number, [])
    patched = 0

    for index, kind in enumerate(shadow_plan):
        if kind is None or index >= len(pics):
            continue
        sp_pr = pics[index].find("p:spPr", NS)
        if sp_pr is None:
            continue
        for old in list(sp_pr.findall("a:effectLst", NS)):
            sp_pr.remove(old)
        sp_pr.append(_effect_element(kind))
        patched += 1

    patched += _patch_footer_text_box(root, slide_number)

    return ET.tostring(root, encoding="utf-8", xml_declaration=False), patched


def apply_shadow_fixes(pptx_path: Path, output_path: Path | None = None) -> int:
    output_path = output_path or pptx_path
    if not pptx_path.exists():
        raise FileNotFoundError(pptx_path)
    source_mode = pptx_path.stat().st_mode & 0o777

    total = 0
    with tempfile.NamedTemporaryFile(delete=False, suffix=".pptx") as handle:
        tmp_path = Path(handle.name)

    try:
        with ZipFile(pptx_path, "r") as src, ZipFile(tmp_path, "w", ZIP_DEFLATED) as dst:
            for info in src.infolist():
                data = src.read(info.filename)
                if info.filename.startswith("ppt/slides/slide") and info.filename.endswith(".xml"):
                    stem = Path(info.filename).stem
                    try:
                        slide_number = int(stem.replace("slide", ""))
                    except ValueError:
                        slide_number = 0
                    if slide_number in PIC_SHADOWS:
                        data, count = _patch_slide(data, slide_number)
                        total += count
                dst.writestr(info, data)

        tmp_path.replace(output_path)
        output_path.chmod(source_mode)
    finally:
        if tmp_path.exists():
            tmp_path.unlink()

    return total


def main() -> None:
    parser = argparse.ArgumentParser(description="Apply fidelity PPTX shadow fixes.")
    parser.add_argument("pptx", type=Path, help="PPTX file to patch")
    parser.add_argument("-o", "--output", type=Path, help="Optional output PPTX path")
    args = parser.parse_args()

    count = apply_shadow_fixes(args.pptx, args.output)
    target = args.output or args.pptx
    print(f"[OK] Applied {count} project-local PPTX fixes: {target}")


if __name__ == "__main__":
    main()
