"""Saves formula results inside a built .xlsx, so viewers that do not calculate (file previews, and
very likely Excel's Protected View for a downloaded file) show numbers instead of empty cells.
openpyxl writes formulas with no saved results. This recalculates a copy in LibreOffice and writes only the
results (<v> and the cell type) into the original file; formulas, styles, charts and validation are untouched,
and fullCalcOnLoad stays on, so a spreadsheet app still recalculates.
Run: python3 cache_values.py FILE.xlsx [...]   (needs soffice). Run it last, after any build script."""
import os, posixpath, re, subprocess, sys, tempfile, zipfile
import xml.etree.ElementTree as ET
from xml.sax.saxutils import escape
M="{http://schemas.openxmlformats.org/spreadsheetml/2006/main}"
R="{http://schemas.openxmlformats.org/officeDocument/2006/relationships}"

def sheet_parts(z):
    """sheet name -> path of its XML inside the zip"""
    rels={r.get("Id"):r.get("Target") for r in ET.fromstring(z.read("xl/_rels/workbook.xml.rels"))}
    out={}
    for s in ET.fromstring(z.read("xl/workbook.xml")).iter(M+"sheet"):
        t=rels[s.get(R+"id")]
        out[s.get("name")]=t.lstrip("/") if t.startswith("/") else posixpath.normpath("xl/"+t)
    return out

def results(path):
    """(sheet, cell) -> (type, text) for every formula cell of a recalculated file"""
    out={}
    with zipfile.ZipFile(path) as z:
        shared=[]
        if "xl/sharedStrings.xml" in z.namelist():
            shared=["".join(t.text or "" for t in si.iter(M+"t")) for si in ET.fromstring(z.read("xl/sharedStrings.xml"))]
        for name,part in sheet_parts(z).items():
            for c in ET.fromstring(z.read(part)).iter(M+"c"):
                if c.find(M+"f") is None: continue
                v=c.find(M+"v"); t=c.get("t","n"); text="" if v is None else (v.text or "")
                if t=="s": t,text="str",shared[int(text)]
                out[(name,c.get("r"))]=(t,text)
    return out

CELL=re.compile(r'<c r="([A-Z]+[0-9]+)"([^>]*?)><f>([^<]*)</f>(?:<v\s*/>|<v>[^<]*</v>)?</c>')

def cache(path):
    with tempfile.TemporaryDirectory() as tmp:
        subprocess.run(["soffice","--headless","--convert-to","xlsx","--outdir",tmp,os.path.abspath(path)],check=True,capture_output=True)
        got=results(os.path.join(tmp,os.path.basename(path)))
    with zipfile.ZipFile(path) as z:
        names={part:name for name,part in sheet_parts(z).items()}
        items=[(i,z.read(i.filename)) for i in z.infolist()]
    done=set()
    def fill(sheet):
        def sub(m):
            ref,attrs,formula=m.groups()
            if (sheet,ref) not in got: raise SystemExit(f"{path}: no result for {sheet}!{ref}")
            t,text=got[(sheet,ref)]
            if t=="n" and text=="": raise SystemExit(f"{path}: empty number for {sheet}!{ref}")
            if t not in ("n","str","b","e"): raise SystemExit(f"{path}: unknown type {t} at {sheet}!{ref}")
            attrs=re.sub(r'\s+t="[^"]*"',"",attrs)+("" if t=="n" else f' t="{t}"')
            done.add((sheet,ref))
            return f'<c r="{ref}"{attrs}><f>{formula}</f><v>{escape(text)}</v></c>'
        return sub
    new=path+".tmp"
    with zipfile.ZipFile(new,"w",zipfile.ZIP_DEFLATED) as z:
        for info,data in items:
            if info.filename in names:
                data=CELL.sub(fill(names[info.filename]),data.decode("utf-8")).encode("utf-8")
            z.writestr(info,data,compress_type=zipfile.ZIP_DEFLATED)
    if done!=set(got):
        os.remove(new); raise SystemExit(f"{path}: filled {len(done)} of {len(got)} formula cells; file left unchanged")
    os.replace(new,path)
    print(f"{os.path.basename(path)}: saved results for {len(done)} formula cells")

if __name__=="__main__":
    if len(sys.argv)<2: raise SystemExit(__doc__)
    for p in sys.argv[1:]: cache(p)
