"""Checks the shipped .xlsx files: every formula has a saved result, and it equals a fresh LibreOffice
recalculation. Run: python3 qa_cached.py   (needs openpyxl and soffice). Exits 1 on any failure."""
import glob, os, subprocess, sys, tempfile
import openpyxl
H=os.path.join(os.path.dirname(os.path.abspath(__file__)),"..")
FILES=sorted(glob.glob(os.path.join(H,"templates","product","*.xlsx"))+glob.glob(os.path.join(H,"propdd","product","*.xlsx")))
fails=[]; total=0
def same(a,b):
    if a in (None,""): return b in (None,"")
    if isinstance(a,(int,float)) and isinstance(b,(int,float)): return abs(a-b)<1e-9
    return a==b
for f in FILES:
    name=os.path.basename(f)
    formulas=openpyxl.load_workbook(f); saved=openpyxl.load_workbook(f,data_only=True)
    with tempfile.TemporaryDirectory() as tmp:
        # recalculate from a copy that has no saved results (openpyxl drops them on save)
        bare=os.path.join(tmp,"bare.xlsx"); formulas.save(bare); out=os.path.join(tmp,"out")
        subprocess.run(["soffice","--headless","--convert-to","xlsx","--outdir",out,bare],check=True,capture_output=True)
        fresh=openpyxl.load_workbook(os.path.join(out,"bare.xlsx"),data_only=True)
    n=nonblank=0
    for ws in formulas:
        for row in ws.iter_rows():
            for c in row:
                if c.data_type!="f": continue
                n+=1; a=saved[ws.title][c.coordinate].value; b=fresh[ws.title][c.coordinate].value
                nonblank+=a not in (None,"")
                if not same(a,b): fails.append(f"{name} {ws.title}!{c.coordinate}: saved {a!r}, recalculated {b!r}")
    if n and not nonblank: fails.append(f"{name}: no saved results at all (run cache_values.py)")
    if not formulas.calculation.fullCalcOnLoad: fails.append(f"{name}: fullCalcOnLoad is off")
    total+=n; print(f"{name}: {n} formulas, {nonblank} show a value without calculating")
if len(FILES)!=4: fails.append(f"expected 4 product files, found {len(FILES)}")
print(f"{total} formula cells checked, {len(fails)} failures")
for x in fails[:40]: print("FAIL",x)
sys.exit(1 if fails else 0)
