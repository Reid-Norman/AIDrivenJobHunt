#!/usr/bin/env python3
"""Build a resume .docx from a JSON spec, check that it fills an exact number of
pages, and set clean document metadata.

Usage:
    python3 build_resume.py spec.json out.docx                    # build only
    python3 build_resume.py spec.json out.docx --pages 1          # build, render, check fill
    python3 build_resume.py spec.json out.docx --pages 2 --fit    # also tune spacing to fill

--pages N    Render with LibreOffice (temporary PDF) and report each page's fill.
             Passes when there are exactly N pages and the last page is at least
             --min-fill full (default 0.85) and at most --max-fill (default 0.99).
--fit        If the check fails, tune line spacing (0.97-1.15), then font size by
             half a point (never below 9.5 pt), and keep the setting that passes.
             Spacing only absorbs a few lines. If it still fails, change the content.

Exit codes: 0 pass, 2 too long (cut content), 3 under-filled (add content), 1 usage error.

Requires python-docx; --pages needs LibreOffice (soffice) and pdftotext (poppler).
Word and LibreOffice wrap lines slightly differently, so always look at the result
in Word before sending.

Spec (see resume-spec-example.json):
{
  "name": "JORDAN EXAMPLE",
  "author": "Jordan Example",            # document metadata; defaults to name
  "contact": ["(555) 555-0142", {"text": "jordan@example.com", "url": "mailto:jordan@example.com"}],
  "header_lines": ["optional centred or left line under the contact line"],
  "layout": {
    "font": "Calibri", "font_size_pt": 10, "name_size_pt": 16,
    "name_align": "center" | "left",
    "heading_style": "ruled" | "plain" | "accent",
    "accent_color": "1F4E79",
    "margins_in": {"top": 0.35, "bottom": 0.3, "side": 0.5},
    "line_spacing": 1.0, "bullet_space_after_pt": 0.4, "section_space_before_pt": 4.5
  },
  "sections": [
    {"title": "SUMMARY", "paragraphs": ["One or two sentences."]},
    {"title": "EXPERIENCE", "entries": [
      {"org": "Northwind Analytics", "location": "Springfield (Hybrid)",
       "roles": [{"title": "Operations Analyst", "dates": "Mar 2023 – Present", "bullets": ["..."]}]}]},
    {"title": "SKILLS", "lines": [{"label": "Tools", "text": "Excel, SQL."}]}
  ]
}
An entry may have "roles", top-level "bullets", or both. A section may use
"entries", "lines" (bold label + text) or "paragraphs" (plain text).
"""
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile

from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_TAB_ALIGNMENT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Inches, Pt, RGBColor
from docx.text.run import Run

PAGE_W_IN, PAGE_H_IN = 8.5, 11.0
DEFAULTS = {
    "font": "Calibri", "font_size_pt": 10.0, "name_size_pt": 16.0, "name_align": "center",
    "heading_style": "ruled", "accent_color": "1F4E79",
    "margins_in": {"top": 0.35, "bottom": 0.3, "side": 0.5},
    "line_spacing": 1.0, "bullet_space_after_pt": 0.4, "section_space_before_pt": 4.5,
}


def layout_of(spec):
    lay = dict(DEFAULTS)
    lay.update(spec.get("layout", {}))
    lay["margins_in"] = dict(DEFAULTS["margins_in"], **spec.get("layout", {}).get("margins_in", {}))
    return lay


class Builder:
    def __init__(self, spec):
        self.spec = spec
        self.lay = layout_of(spec)
        self.color = RGBColor.from_string(self.lay["accent_color"].upper())

    def font(self, run, size, bold=False, italic=False, color=None):
        name = self.lay["font"]
        run.font.name = name
        rpr = run._element.get_or_add_rPr()
        rfonts = rpr.find(qn("w:rFonts"))
        if rfonts is None:
            rfonts = OxmlElement("w:rFonts")
            rpr.insert(0, rfonts)
        for attr in ("w:ascii", "w:hAnsi", "w:cs", "w:eastAsia"):
            rfonts.set(qn(attr), name)
        run.font.size = Pt(size)
        run.bold = bold or None
        run.italic = italic or None
        if color is not None:
            run.font.color.rgb = color

    def spacing(self, p, before=0.0, after=0.0):
        pf = p.paragraph_format
        pf.space_before = Pt(before)
        pf.space_after = Pt(after)
        pf.line_spacing = float(self.lay["line_spacing"])

    def align(self, p):
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER if self.lay["name_align"] == "center" else WD_ALIGN_PARAGRAPH.LEFT

    def hyperlink(self, p, text, url, size):
        rel_type = "http://schemas.openxmlformats.org/officeDocument/2006/relationships/hyperlink"
        r_id = p.part.relate_to(url, rel_type, is_external=True)
        link = OxmlElement("w:hyperlink")
        link.set(qn("r:id"), r_id)
        r = OxmlElement("w:r")
        link.append(r)
        p._p.append(link)
        run = Run(r, p)
        run.text = text
        self.font(run, size, color=self.color)

    def border(self, p):
        ppr = p._p.get_or_add_pPr()
        bdr = OxmlElement("w:pBdr")
        bottom = OxmlElement("w:bottom")
        color = self.lay["accent_color"] if self.lay["heading_style"] == "accent" else "000000"
        for k, v in (("w:val", "single"), ("w:sz", "6"), ("w:space", "1"), ("w:color", color)):
            bottom.set(qn(k), v)
        bdr.append(bottom)
        ppr.append(bdr)

    def numbering(self, doc):
        numbering = doc.part.numbering_part.element
        abstract = OxmlElement("w:abstractNum")
        abstract.set(qn("w:abstractNumId"), "90")
        lvl = OxmlElement("w:lvl")
        lvl.set(qn("w:ilvl"), "0")
        for tag, val in (("w:start", "1"), ("w:numFmt", "bullet"), ("w:lvlText", "●"), ("w:lvlJc", "left")):
            el = OxmlElement(tag)
            el.set(qn("w:val"), val)
            lvl.append(el)
        ppr = OxmlElement("w:pPr")
        ind = OxmlElement("w:ind")
        ind.set(qn("w:left"), "720")
        ind.set(qn("w:hanging"), "360")
        ppr.append(ind)
        lvl.append(ppr)
        rpr = OxmlElement("w:rPr")
        sz = OxmlElement("w:sz")
        sz.set(qn("w:val"), "14")
        rpr.append(sz)
        lvl.append(rpr)
        abstract.append(lvl)
        first = numbering.find(qn("w:num"))
        if first is not None:
            first.addprevious(abstract)
        else:
            numbering.append(abstract)
        num = OxmlElement("w:num")
        num.set(qn("w:numId"), "90")
        ref = OxmlElement("w:abstractNumId")
        ref.set(qn("w:val"), "90")
        num.append(ref)
        numbering.append(num)
        return "90"

    def bullet(self, doc, num_id, text):
        size = float(self.lay["font_size_pt"])
        p = doc.add_paragraph()
        ppr = p._p.get_or_add_pPr()
        numpr = OxmlElement("w:numPr")
        ilvl = OxmlElement("w:ilvl")
        ilvl.set(qn("w:val"), "0")
        nid = OxmlElement("w:numId")
        nid.set(qn("w:val"), num_id)
        numpr.append(ilvl)
        numpr.append(nid)
        ppr.append(numpr)
        self.spacing(p, 0, float(self.lay["bullet_space_after_pt"]))
        self.font(p.add_run(text), size)

    def two_sided(self, doc, left, right, bold=False, italic=False):
        size = float(self.lay["font_size_pt"])
        side = float(self.lay["margins_in"]["side"])
        p = doc.add_paragraph()
        p.paragraph_format.keep_with_next = True
        p.paragraph_format.tab_stops.add_tab_stop(Inches(PAGE_W_IN - 2 * side), WD_TAB_ALIGNMENT.RIGHT)
        self.spacing(p)
        self.font(p.add_run(left), size, bold=bold, italic=italic)
        if right:
            self.font(p.add_run("\t"), size)
            self.font(p.add_run(right), size, italic=italic)

    def heading(self, doc, title):
        size = float(self.lay["font_size_pt"])
        p = doc.add_paragraph()
        p.paragraph_format.keep_with_next = True
        style = self.lay["heading_style"]
        if style in ("ruled", "accent"):
            self.border(p)
        self.spacing(p, float(self.lay["section_space_before_pt"]), 2)
        color = self.color if style == "accent" else None
        self.font(p.add_run(title), size + (0.5 if style == "accent" else 0), bold=True, color=color)

    def build(self, out_path):
        lay, spec = self.lay, self.spec
        size = float(lay["font_size_pt"])
        doc = Document()
        sec = doc.sections[0]
        sec.page_width, sec.page_height = Inches(PAGE_W_IN), Inches(PAGE_H_IN)
        sec.left_margin = sec.right_margin = Inches(float(lay["margins_in"]["side"]))
        sec.top_margin = Inches(float(lay["margins_in"]["top"]))
        sec.bottom_margin = Inches(float(lay["margins_in"]["bottom"]))
        doc.styles["Normal"].font.name = lay["font"]
        doc.styles["Normal"].font.size = Pt(size)
        num_id = self.numbering(doc)

        p = doc.paragraphs[0] if doc.paragraphs else doc.add_paragraph()
        self.align(p)
        self.spacing(p, 0, 0.5)
        self.font(p.add_run(spec["name"]), float(lay["name_size_pt"]), bold=True,
                  color=self.color if lay["heading_style"] == "accent" else None)

        p = doc.add_paragraph()
        self.align(p)
        self.spacing(p, 0, 1.5)
        for i, item in enumerate(spec.get("contact", [])):
            if i:
                self.font(p.add_run("  ·  "), size - 1)
            if isinstance(item, dict):
                self.hyperlink(p, item["text"], item["url"], size - 1)
            else:
                self.font(p.add_run(item), size - 1)
        for line in spec.get("header_lines", []):
            p = doc.add_paragraph()
            self.align(p)
            self.spacing(p, 0, 1.5)
            self.font(p.add_run(line), size - 1)

        for section in spec["sections"]:
            self.heading(doc, section["title"])
            for text in section.get("paragraphs", []):
                p = doc.add_paragraph()
                self.spacing(p, 0, float(lay["bullet_space_after_pt"]) + 1)
                self.font(p.add_run(text), size)
            for line in section.get("lines", []):
                p = doc.add_paragraph()
                self.spacing(p, 0, float(lay["bullet_space_after_pt"]))
                if line.get("label"):
                    self.font(p.add_run(line["label"] + ": "), size, bold=True)
                self.font(p.add_run(line["text"]), size)
            for entry in section.get("entries", []):
                self.two_sided(doc, entry["org"], entry.get("location", ""), bold=True)
                for role in entry.get("roles", []):
                    self.two_sided(doc, role["title"], role.get("dates", ""), italic=True)
                    for b in role.get("bullets", []):
                        self.bullet(doc, num_id, b)
                for b in entry.get("bullets", []):
                    self.bullet(doc, num_id, b)

        author = spec.get("author") or spec["name"].title()
        cp = doc.core_properties
        cp.author = author
        cp.last_modified_by = author
        cp.title = f"{author} Resume"
        cp.comments = ""
        cp.keywords = ""
        cp.subject = ""
        cp.category = ""
        doc.save(out_path)


def measure(docx_path, spec):
    """Return the usable-area fill (0-1) of each rendered page."""
    lay = layout_of(spec)
    top, bottom = float(lay["margins_in"]["top"]), float(lay["margins_in"]["bottom"])
    tmp = tempfile.mkdtemp()
    try:
        subprocess.run(["soffice", "--headless", "--convert-to", "pdf", "--outdir", tmp, docx_path],
                       check=True, capture_output=True, timeout=180)
        pdf = os.path.join(tmp, os.path.splitext(os.path.basename(docx_path))[0] + ".pdf")
        bbox = subprocess.run(["pdftotext", "-bbox", pdf, "-"], capture_output=True, text=True).stdout
        usable = (PAGE_H_IN - top - bottom) * 72
        fills = []
        for page in re.findall(r"<page[^>]*>(.*?)</page>", bbox, re.S):
            ys = [float(y) for y in re.findall(r'yMax="([\d.]+)"', page)]
            fills.append(max(0.0, (max(ys) - top * 72) / usable) if ys else 0.0)
        return fills
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


def verdict(fills, pages, lo, hi):
    if len(fills) > pages or (len(fills) == pages and fills[-1] > hi):
        return 2
    if len(fills) < pages or fills[-1] < lo:
        return 3
    return 0


def report(fills, pages, lo, hi, settings=None):
    code = verdict(fills, pages, lo, hi)
    shown = " ".join(f"p{i + 1}={f:.0%}" for i, f in enumerate(fills))
    msg = {0: "PASS", 2: "TOO LONG: cut content", 3: "UNDER-FILLED: add content"}[code]
    extra = f" settings={settings}" if settings else ""
    print(f"target_pages={pages} rendered_pages={len(fills)} {shown} -> {msg}{extra}")
    return code


def with_layout(spec, **changes):
    s = json.loads(json.dumps(spec))
    s.setdefault("layout", {}).update(changes)
    return s


def fit(spec, out_path, pages, lo, hi):
    target = (lo + hi) / 2
    base_size = float(layout_of(spec)["font_size_pt"])
    Builder(with_layout(spec, line_spacing=1.15)).build(out_path)
    loose = measure(out_path, spec)
    underfilled = len(loose) < pages or loose[-1] < lo
    sizes = [base_size, base_size + 0.5] if underfilled else [base_size, max(9.5, base_size - 0.5)]
    last = None
    for size in sizes:
        a, b = 0.97, 1.15
        for _ in range(8):
            mid = round((a + b) / 2, 4)
            trial = with_layout(spec, font_size_pt=size, line_spacing=mid,
                                bullet_space_after_pt=max(float(layout_of(spec)["bullet_space_after_pt"]), 1.0))
            Builder(trial).build(out_path)
            fills = measure(out_path, trial)
            last = (fills, trial)
            if verdict(fills, pages, lo, hi) == 0:
                report(fills, pages, lo, hi, trial["layout"])
                print("fit: passed; copy these layout settings into the spec so later builds match")
                return 0
            if len(fills) > pages or (len(fills) == pages and fills[-1] > target):
                b = mid
            else:
                a = mid
    fills, trial = last
    Builder(trial).build(out_path)
    return report(fills, pages, lo, hi, trial["layout"])


def main(argv):
    if len(argv) < 2:
        print(__doc__)
        return 1

    def opt(name, default):
        return type(default)(argv[argv.index(name) + 1]) if name in argv else default

    with open(argv[0], encoding="utf-8") as f:
        spec = json.load(f)
    out = argv[1]
    Builder(spec).build(out)
    print(f"wrote {out}")
    pages = opt("--pages", 0)
    if not pages:
        return 0
    lo, hi = opt("--min-fill", 0.85), opt("--max-fill", 0.99)
    code = report(measure(out, spec), pages, lo, hi)
    if code and "--fit" in argv:
        code = fit(spec, out, pages, lo, hi)
    return code


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
