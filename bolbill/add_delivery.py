from pathlib import Path
import shutil

folder = Path(__file__).parent
app = folder / "app.py"
code = app.read_text(encoding="utf-8")

SHIPPING = '''from fastapi.responses import HTMLResponse


def setup(app, database, HEAD):
    _, columns = database("PRAGMA table_info(orders)")
    if not any(c[1] == "address" for c in columns):
        database("ALTER TABLE orders ADD COLUMN address TEXT DEFAULT ''")

    PAGE = HEAD + """<h1>To be shipped<small>Orders marked ready</small></h1>
<p><a href="/staff">Back to packing</a></p><div id="list"></div>
<script>
async function load(){
  try{
    const orders=await api("/api/orders/ready",null,"GET"), list=document.getElementById("list");
    list.textContent="";
    if(!orders.length) add(list,"p","Nothing waiting to be shipped.");
    for(const o of orders){
      const row=add(list,"div","");row.className="row";
      add(row,"strong","#"+o.id+"  Rs "+o.total.toFixed(2));
      add(row,"div",o.items);
      add(row,"div","Deliver to: "+(o.address||"no address"));
      add(row,"button","Mark shipped").onclick=async()=>{await api("/api/orders/"+o.id+"/shipped");load()};
    }
  }catch(e){document.getElementById("list").textContent="Lost connection. Retrying…"}
}
load();setInterval(load,5000);
</script>"""

    @app.get("/staff/shipping", response_class=HTMLResponse)
    def page():
        return PAGE

    @app.get("/api/orders/ready")
    def ready_orders():
        _, rows = database("SELECT id, items, total, address FROM orders "
                           "WHERE status='ready' AND total>0 ORDER BY id")
        return [{"id": r[0], "items": r[1], "total": r[2], "address": r[3]} for r in rows]

    @app.post("/api/orders/{number}/shipped")
    def shipped(number: int):
        database("UPDATE orders SET status='shipped' WHERE id=? AND status='ready'", (number,))
        return {}
'''

CHANGES = [
    ("    lines: List[Line]", "    lines: List[Line]\n    address: str = Field(min_length=10, max_length=300)"),
    ('"INSERT INTO orders (items, total) VALUES (?, ?)", (items, total)',
     '"INSERT INTO orders (items, total, address) VALUES (?, ?, ?)", (items, total, basket.address.strip())'),
    ("SELECT id, items, total FROM orders WHERE status='pending'",
     "SELECT id, items || CASE WHEN address!='' THEN char(10)||'Deliver to: '||address ELSE '' END, total "
     "FROM orders WHERE status='pending'"),
    ('<button class="main" id="confirm" hidden>Confirm order</button>',
     '<div id="delivery" hidden><h2>Delivery address</h2><textarea id="address" rows="3" maxlength="300" '
     'aria-label="Delivery address" placeholder="House number, street, area, city, PIN code"></textarea></div>\n'
     '<button class="main" id="confirm" hidden>Confirm order</button>'),
    ('$("confirm").hidden=!done.length;', '$("confirm").hidden=$("delivery").hidden=!done.length;'),
    ('$("confirm").hidden=true}', '$("confirm").hidden=$("delivery").hidden=true}'),
    ('$("confirm").onclick=async()=>{',
     '$("confirm").onclick=async()=>{\n  const address=$("address").value.trim();\n'
     '  if(address.length<10) return alert("Please enter your full delivery address.");'),
    ('api("/api/orders",{lines:', 'api("/api/orders",{address,lines:'),
    ('clear();$("text").value="";$("status")', 'clear();$("text").value=$("address").value="";$("status")'),
    ('<a href="/staff/password">Change password</a>',
     '<a href="/staff/shipping">To be shipped</a> · <a href="/staff/password">Change password</a>'),
]

if "shipping.setup" in code:
    raise SystemExit("Already added.")
for old, new in CHANGES:
    if code.count(old) != 1:
        raise SystemExit("Nothing changed. Could not find: " + old)
    code = code.replace(old, new)

shutil.copy(app, folder / "app_before_delivery.py")
(folder / "shipping.py").write_text(SHIPPING, encoding="utf-8")
app.write_text(code.rstrip() + "\n\nimport shipping\nshipping.setup(app, database, HEAD)\n", encoding="utf-8")
print("Added delivery address and shipping page.")