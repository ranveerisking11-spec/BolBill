from pathlib import Path
import shutil

folder = Path(__file__).parent
texts = {n: (folder / n).read_text(encoding="utf-8") for n in ("app.py", "shipping.py")}

COMPLAINT_BOX = '''<button class="main" id="confirm" hidden>Confirm order</button>
<h2>Complaint or question?</h2>
<textarea id="complaint" rows="3" maxlength="400" aria-label="Your complaint" placeholder="Tell the staff what went wrong. Add your order number."></textarea>
<button id="send">Send to staff</button><p id="sent" role="status"></p>
<script>
document.getElementById("send").onclick=async()=>{
  const box=document.getElementById("complaint"), note=document.getElementById("sent");
  if(!box.value.trim()) return note.textContent="Please write your complaint first.";
  try{await api("/api/complaints",{text:box.value.trim()});box.value="";note.textContent="Sent. The staff can see it now."}
  catch(e){note.textContent="Not sent. Please ask at the counter."}
};
</script>'''

COMPLAINT_ROUTE = '''@app.post("/api/complaints")
def complain(note: Text):
    database("INSERT INTO orders (items, total) VALUES (?, 0)", ("Complaint: " + note.text,))
    return {}


# --- staff password ---'''

RENAME_ROUTE = '''def taken(name):
    return name.lower() in ([n.lower() for n in load_users()] or ["staff"])


class Rename(BaseModel):
    current: str = Field(max_length=100)
    username: str = Field(pattern="^[A-Za-z0-9_]{3,20}$")


@app.post("/staff/username")
def change_username(account: Rename, request: Request):
    old = who(request)
    if not correct(old, account.current):
        raise HTTPException(400, "Your current password is wrong.")
    if taken(account.username):
        raise HTTPException(400, "You cannot use that username. It is already taken.")
    save_user(old, account.current)
    users = load_users()
    users[account.username] = users.pop(old)
    USERS.write_text("".join(n + " " + s + " " + h + chr(10) for n, (s, h) in users.items()))
    return {}


@app.post("/staff/users")'''

CHANGES = [
    ("app.py", '<button class="main" id="confirm" hidden>Confirm order</button>', COMPLAINT_BOX),
    ("app.py", "# --- staff password ---", COMPLAINT_ROUTE),
    ("app.py", '@app.post("/staff/users")', RENAME_ROUTE),
    ("app.py", 'if account.username in load_users() or account.username == "staff":', "if taken(account.username):"),
    ("app.py", '"That username is taken."', '"You cannot use that username. It is already taken."'),
    ("app.py", "    save_user(who(request), change.new)",
     '    if change.new == change.current:\n        raise HTTPException(400, "Choose a password different from your current one.")\n'
     "    save_user(who(request), change.new)"),
    ("app.py", "<h2>Add a staff account</h2>",
     '<h2>Change my username</h2>\n<input id="myname" placeholder="New username" aria-label="My new username">\n'
     '<button class="main" id="rename">Save username</button>\n<h2>Add a staff account</h2>'),
    ("app.py", '$("create").onclick=',
     '$("rename").onclick=()=>send("/staff/username",{current:$("current").value,username:$("myname").value},'
     '"Username changed. Log in again when asked.");\n$("create").onclick='),
    ("shipping.py", "database(\"UPDATE orders SET status='shipped' WHERE id=? AND status='ready'\", (number,))",
     "log_shipped(database, number)"),
]

LOG = '''

def log_shipped(database, number):
    _, rows = database("SELECT items, total, address FROM orders WHERE id=? AND status='ready'", (number,))
    if not rows:
        return
    items, total, address = rows[0]
    line = (f"{datetime.now():%Y-%m-%d %H:%M} | Order #{number} | Rs {total:.2f} | "
            f"{' '.join(items.split())} | {' '.join((address or 'no address').split())}")
    with open(Path(__file__).with_name("shipped_orders.txt"), "a", encoding="utf-8") as log:
        log.write(line + chr(10))
    database("UPDATE orders SET status='shipped' WHERE id=?", (number,))
'''

if "log_shipped" in texts["shipping.py"]:
    raise SystemExit("Already added.")
for name, old, new in CHANGES:
    if texts[name].count(old) != 1:
        raise SystemExit("Nothing changed. Could not find in " + name + ": " + old)
    texts[name] = texts[name].replace(old, new)

texts["shipping.py"] = "from datetime import datetime\nfrom pathlib import Path\n" + texts["shipping.py"] + LOG
for name, text in texts.items():
    shutil.copy(folder / name, folder / name.replace(".py", "_before_features.py"))
    (folder / name).write_text(text, encoding="utf-8")
print("New features added.")