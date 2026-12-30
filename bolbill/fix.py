from pathlib import Path
import shutil

app = Path(__file__).with_name("app.py")
code = app.read_text(encoding="utf-8")

FIXES = [
    # "bada"/"chota" must not hide products that have no 1kg/500g size
    ('if "1kg" in PRODUCTS[i][0]]', 'if "1kg" in PRODUCTS[i][0]] or matches'),
    ('if "500g" in PRODUCTS[i][0]]', 'if "500g" in PRODUCTS[i][0]] or matches'),
    # "lal mirch" should mean red chilli
    ('"chilli mirch mirchi"),', '"lal red chilli mirch mirchi"),'),
    # never bill half a packet or bottle
    ('const choose=c=>{l.pick=c;',
     'const choose=c=>{if(!["kg","dozen"].includes(c.unit)&&!Number.isInteger(l.quantity))'
     '{l.choices=[];label.textContent=c.name+" is sold only in whole numbers. It is not on the bill.";return}l.pick=c;'),
]

for old, new in FIXES:
    if new in code:
        continue
    if code.count(old) != 1:
        raise SystemExit("Nothing changed. Could not find: " + old)
    code = code.replace(old, new)

shutil.copy(app, app.with_name("app_before_fix.py"))
app.write_text(code, encoding="utf-8")
print("Fixed app.py. Old copy saved as app_before_fix.py")