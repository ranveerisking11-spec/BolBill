from pathlib import Path
import shutil

app = Path(__file__).with_name("app.py")
code = app.read_text(encoding="utf-8")

FIXES = [
    ('"potato aloo"', '"potato aloo aalu alu"'),
    ('"onion pyaz pyaaz"', '"onion pyaz pyaaz pyaj"'),
    ('"milk doodh"', '"milk doodh dudh"'),
    ('{"chota", "small", "500g"}', '{"chota", "chhota", "chotta", "small", "500g"}'),
]

for old, new in FIXES:
    if new in code:
        continue
    if code.count(old) != 1:
        raise SystemExit("Nothing changed. Could not find: " + old)
    code = code.replace(old, new)

shutil.copy(app, app.with_name("app_before_fix2.py"))
app.write_text(code, encoding="utf-8")
print("Fixed app.py.")
print("Half-packet check:", "present" if "sold only in whole numbers" in code else "MISSING: run fix.py")