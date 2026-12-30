from pathlib import Path
import re, shutil

app = Path(__file__).with_name("app.py")
code = app.read_text(encoding="utf-8")

STYLE = """<style>
:root{--g:#0b6b45;--bg:#f4f1e8;--card:#fff;--ink:#17261f;--line:#dcd8ca}
@media(prefers-color-scheme:dark){:root{--g:#4cc38a;--bg:#101613;--card:#1a231e;--ink:#eaf2ed;--line:#33413a}}
*{box-sizing:border-box}
body{font:17px/1.5 system-ui,sans-serif;max-width:36rem;margin:auto;padding:1rem 1rem 3rem;background:var(--bg);color:var(--ink)}
h1{background:#0b6b45;color:#fff;border-radius:16px;padding:1rem 1.2rem;margin:0 0 1rem;font-size:1.6rem}
h1 small{display:block;font-size:.9rem;font-weight:400;opacity:.85}
textarea,input{width:100%;font:inherit;padding:.8rem;margin:.3rem 0;border:1px solid var(--line);border-radius:12px;background:var(--card);color:var(--ink)}
button{font:inherit;font-weight:600;padding:.7rem 1.1rem;margin:.3rem .3rem .3rem 0;border:2px solid var(--g);background:var(--card);color:var(--g);border-radius:12px;cursor:pointer}
button.main,#talk{background:#0b6b45;border-color:#0b6b45;color:#fff}
button:disabled{opacity:.45}
:focus-visible{outline:3px solid #e8a317;outline-offset:2px}
a{color:var(--g)}
.row{background:var(--card);border:1px solid var(--line);border-left:5px solid var(--g);border-radius:12px;padding:.8rem 1rem;margin:.6rem 0;white-space:pre-line}
#total{text-align:right;font-size:1.5rem}
#confirm{width:100%;padding:1rem}
[hidden]{display:none!important}
</style>"""

LOCK = '''# --- staff password ---
import base64, hashlib, os, secrets
from fastapi.responses import Response

PASSFILE = Path(__file__).with_name("staff_password.txt")


def scramble(password, salt):
    return hashlib.pbkdf2_hmac("sha256", password.encode(), bytes.fromhex(salt), 200000).hex()


def correct(password):
    if PASSFILE.exists():
        salt, saved = PASSFILE.read_text().split()
        return secrets.compare_digest(scramble(password, salt), saved)
    first = os.environ.get("STAFF_PASSWORD", "")
    return bool(first) and secrets.compare_digest(password.encode(), first.encode())


@app.middleware("http")
async def staff_only(request, call_next):
    path = request.url.path.rstrip("/")
    customer_order = path == "/api/orders" and request.method == "POST"
    if path.startswith("/staff") or (path.startswith("/api/orders") and not customer_order):
        try:
            kind, value = request.headers.get("authorization", "").split()
            user, password = base64.b64decode(value).decode().split(":", 1)
            allowed = kind == "Basic" and user == "staff" and correct(password)
        except ValueError:
            allowed = False
        if not allowed:
            return Response("Staff only", 401, {"WWW-Authenticate": 'Basic realm="staff"'})
    return await call_next(request)


class Change(BaseModel):
    current: str = Field(max_length=100)
    new: str = Field(min_length=8, max_length=100)


@app.post("/staff/password")
def change_password(change: Change):
    if not correct(change.current):
        raise HTTPException(400, "Current password is wrong.")
    salt = secrets.token_hex(16)
    PASSFILE.write_text(salt + " " + scramble(change.new, salt))
    return {}


PASSWORD_PAGE = HEAD + """<h1>Change password<small>Staff only</small></h1>
<input id="current" type="password" placeholder="Current password" aria-label="Current password">
<input id="new" type="password" placeholder="New password (8 or more characters)" aria-label="New password">
<input id="again" type="password" placeholder="Type the new password again" aria-label="Repeat new password">
<button class="main" id="save">Save password</button>
<p id="status" role="status"></p><a href="/staff">Back to orders</a>
<script>
const $=id=>document.getElementById(id);
$("save").onclick=async()=>{
  if($("new").value.length<8) return $("status").textContent="Use at least 8 characters.";
  if($("new").value!==$("again").value) return $("status").textContent="The new passwords do not match.";
  try{
    await api("/staff/password",{current:$("current").value,new:$("new").value});
    $("status").textContent="Saved. Your browser will ask you to log in with the new password.";
  }catch(e){$("status").textContent=e.message}
};
</script>"""


@app.get("/staff/password", response_class=HTMLResponse)
def password_page():
    return PASSWORD_PAGE
'''

marker = "# --- staff password ---"
if "PASSFILE" in code:
    raise SystemExit("Already upgraded.")
for needed in (marker, "<style>", "</style>", "<h1>BolBill</h1>", "<h1>Orders to pack</h1>"):
    if code.count(needed) != 1:
        raise SystemExit("Nothing changed. Could not find: " + needed)

shutil.copy(app, app.with_name("app_before_upgrade.py"))
code = code[:code.index(marker)] + LOCK
code = re.sub(r"<style>.*?</style>", lambda m: STYLE, code, flags=re.S)
code = code.replace("<h1>BolBill</h1>", "<h1>BolBill<small>Speak or type your order</small></h1>")
code = code.replace("<h1>Orders to pack</h1>",
                    '<h1>Orders to pack<small>Updates on its own</small></h1><p><a href="/staff/password">Change password</a></p>')
app.write_text(code, encoding="utf-8")
print("Upgraded. Old copy saved as app_before_upgrade.py")