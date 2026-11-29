"""Checks built .xlsx files for things Excel rejects but LibreOffice accepts: XML parts against the
ISO/IEC 29500 (transitional) schemas, relationship and content-type bookkeeping, and cell/formula rules.
It is not a test in Excel. The schemas are not in this repo; pass their folder (the one holding
ISO-IEC29500-4_2016/ and ecma/) with --schemas.
Run: python3 qa_ooxml.py --schemas DIR FILE.xlsx [...]"""
import argparse, posixpath, re, sys, zipfile
from pathlib import Path
from lxml import etree

M = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"
PR = "http://schemas.openxmlformats.org/package/2006/relationships"
CT = "http://schemas.openxmlformats.org/package/2006/content-types"
# part path pattern -> schema file (relative to --schemas)
ISO = "ISO-IEC29500-4_2016/"
PARTS = [
    (r"xl/workbook\.xml$", ISO + "sml.xsd"), (r"xl/worksheets/[^/]+\.xml$", ISO + "sml.xsd"),
    (r"xl/styles\.xml$", ISO + "sml.xsd"), (r"xl/sharedStrings\.xml$", ISO + "sml.xsd"),
    (r"xl/charts/chart\d+\.xml$", ISO + "dml-chart.xsd"),
    (r"xl/drawings/drawing\d+\.xml$", ISO + "dml-spreadsheetDrawing.xsd"),
    (r"xl/theme/[^/]+\.xml$", ISO + "dml-main.xsd"),
    (r"docProps/app\.xml$", ISO + "shared-documentPropertiesExtended.xsd"),
    (r"\[Content_Types\]\.xml$", "ecma/fouth-edition/opc-contentTypes.xsd"),
    (r".*_rels/[^/]*\.rels$", "ecma/fouth-edition/opc-relationships.xsd"),
]
# functions newer than Excel 2007: Excel shows #NAME? unless they are stored with the _xlfn. prefix
NEW_FUNCS = ("AGGREGATE CONCAT TEXTJOIN IFS SWITCH MAXIFS MINIFS XLOOKUP XMATCH FILTER SORT SORTBY UNIQUE "
             "SEQUENCE LET LAMBDA IFNA DAYS ISOWEEKNUM STDEV.S STDEV.P PERCENTILE.INC RANK.EQ NORM.S.DIST").split()

def load_schemas(root):
    cache = {}
    def get(rel):
        if rel not in cache:
            cache[rel] = etree.XMLSchema(etree.parse(str(root / rel)))
        return cache[rel]
    return get

def check(path, schema):
    bad, checked, skipped = [], 0, []
    with zipfile.ZipFile(path) as z:
        if z.testzip(): bad.append("zip: damaged member")
        names = z.namelist()
        if len(names) != len(set(names)): bad.append("zip: duplicate member names")
        xml = {}
        for n in names:
            if n.endswith((".xml", ".rels")):
                try: xml[n] = etree.fromstring(z.read(n))
                except etree.XMLSyntaxError as e: bad.append(f"{n}: not well-formed: {e}")
        for n, doc in xml.items():
            rel = next((s for p, s in PARTS if re.match(p, n)), None)
            if rel is None: skipped.append(n); continue
            checked += 1
            s = schema(rel)
            if not s.validate(doc):
                for e in list(s.error_log)[:5]: bad.append(f"{n}: line {e.line}: {e.message}")
        # content types and relationships
        types = xml["[Content_Types].xml"]
        defaults = {d.get("Extension").lower() for d in types.iter(f"{{{CT}}}Default")}
        overrides = {o.get("PartName").lstrip("/") for o in types.iter(f"{{{CT}}}Override")}
        for n in names:
            if n not in overrides and n.rsplit(".", 1)[-1].lower() not in defaults: bad.append(f"{n}: no content type")
        for o in overrides - set(names): bad.append(f"content type listed for missing part {o}")
        for n, doc in xml.items():
            if not n.endswith(".rels"): continue
            base = posixpath.dirname(posixpath.dirname(n))
            ids = [r.get("Id") for r in doc]
            if len(ids) != len(set(ids)): bad.append(f"{n}: duplicate relationship ids")
            for r in doc.iter(f"{{{PR}}}Relationship"):
                if r.get("TargetMode") == "External": bad.append(f"{n}: external link {r.get('Target')}"); continue
                t = r.get("Target")
                t = t.lstrip("/") if t.startswith("/") else posixpath.normpath(posixpath.join(base, t))
                if t not in names: bad.append(f"{n}: missing target {t}")
        # cells
        nxf = len(xml["xl/styles.xml"].find(f"{{{M}}}cellXfs"))
        shared = len(xml["xl/sharedStrings.xml"]) if "xl/sharedStrings.xml" in xml else 0
        cells = formulas = 0
        for n, doc in xml.items():
            if not n.startswith("xl/worksheets/") or n.endswith(".rels"): continue
            last_row = 0
            for row in doc.iter(f"{{{M}}}row"):
                r = int(row.get("r")); last_col = 0
                if r <= last_row: bad.append(f"{n}: row {r} out of order")
                last_row = r
                for c in row:
                    cells += 1
                    ref = c.get("r"); m = re.fullmatch(r"([A-Z]+)(\d+)", ref)
                    col = 0
                    for ch in m.group(1): col = col * 26 + ord(ch) - 64
                    if int(m.group(2)) != r or col <= last_col: bad.append(f"{n}: cell {ref} out of order")
                    last_col = col
                    if int(c.get("s", 0)) >= nxf: bad.append(f"{n}!{ref}: style index out of range")
                    t = c.get("t", "n"); v = c.find(f"{{{M}}}v"); f = c.find(f"{{{M}}}f")
                    text = None if v is None else (v.text or "")
                    if t == "s" and not (text or "").isdigit() or t == "s" and int(text) >= shared: bad.append(f"{n}!{ref}: bad shared string")
                    if t == "n" and text is not None:
                        try: float(text)
                        except ValueError: bad.append(f"{n}!{ref}: number cell holds {text!r}")
                    if t == "b" and text not in ("0", "1"): bad.append(f"{n}!{ref}: boolean cell holds {text!r}")
                    if t == "e" and text not in ("#N/A", "#REF!", "#VALUE!", "#DIV/0!", "#NAME?", "#NUM!", "#NULL!"): bad.append(f"{n}!{ref}: unknown error {text!r}")
                    if t == "str" and f is None: bad.append(f"{n}!{ref}: text-result type without a formula")
                    if text is not None and len(text) > 32767: bad.append(f"{n}!{ref}: value too long")
                    if f is not None: formulas += 1
        # formula text wherever it is stored (cells, conditional formats, validation, names, charts)
        nformula = 0
        for n, doc in xml.items():
            if not n.startswith("xl/"): continue
            for e in doc.iter():
                if not isinstance(e.tag, str) or e.tag.rsplit("}", 1)[-1] not in ("f", "formula", "formula1", "formula2", "definedName"): continue
                s = e.text or ""; nformula += 1
                bare = re.sub(r'"[^"]*"', '""', s)
                if len(s) > 8192: bad.append(f"{n}: formula over 8192 characters")
                if s.startswith("="): bad.append(f"{n}: stored formula starts with '=': {s[:60]}")
                if bare.count("(") != bare.count(")"): bad.append(f"{n}: unbalanced brackets: {s[:60]}")
                for fn in NEW_FUNCS:
                    if re.search(r"(?<![A-Z0-9_.])" + re.escape(fn) + r"\(", bare): bad.append(f"{n}: {fn} needs _xlfn. prefix: {s[:60]}")
                if any(len(q) > 255 for q in re.findall(r'"((?:[^"]|"")*)"', s)): bad.append(f"{n}: text constant over 255 characters in formula")
                depth = peak = 0
                for ch in bare:
                    if ch == "(": depth += 1; peak = max(peak, depth)
                    elif ch == ")": depth -= 1
                if peak > 65: bad.append(f"{n}: nesting over Excel's limit")
        # data validation text limits
        for n, doc in xml.items():
            for d in doc.iter(f"{{{M}}}dataValidation"):
                for a, lim in (("errorTitle", 32), ("promptTitle", 32), ("error", 225), ("prompt", 255)):
                    if len(d.get(a) or "") > lim: bad.append(f"{n}: validation {a} over {lim} characters")
                f1 = d.find(f"{{{M}}}formula1")
                if f1 is not None and len(f1.text or "") > 255: bad.append(f"{n}: validation list over 255 characters")
        sheet_names = [s.get("name") for s in xml["xl/workbook.xml"].iter(f"{{{M}}}sheet")]
        for s in sheet_names:
            if len(s) > 31 or re.search(r"[\\/?*\[\]:]", s): bad.append(f"sheet name not allowed in Excel: {s}")
    return bad, checked, skipped, cells, formulas, nformula

if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--schemas", required=True, type=Path); ap.add_argument("files", nargs="+")
    a = ap.parse_args(); get = load_schemas(a.schemas); total = 0
    for p in a.files:
        bad, checked, skipped, cells, formulas, nformula = check(p, get)
        total += len(bad)
        print(f"{Path(p).name}: {checked} parts against schemas, {cells} cells ({formulas} formula cells, "
              f"{nformula} stored formulas) -> {len(bad)} problem(s); no schema for: {', '.join(skipped) or 'none'}")
        for b in bad[:40]: print("  ", b)
    sys.exit(1 if total else 0)
