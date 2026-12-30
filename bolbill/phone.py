from pathlib import Path
import shutil

app = Path(__file__).with_name("app.py")
code = app.read_text(encoding="utf-8")

LOCK = '''

# --- staff password ---
import base64, os, secrets
from fastapi.responses import Response


@app.middleware("http")
async def staff_only(request, call_next):
    path = request.url.path.rstrip("/")
    customer_order = path == "/api/orders" and request.method == "POST"
    if path == "/staff" or (path.startswith("/api/orders") and not customer_order):
        password = os.environ.get("STAFF_PASSWORD", "")
        expected = "Basic " + base64.b64encode(("staff:" + password).encode()).decode()
        given = request.headers.get("authorization", "")
        if not password or not secrets.compare_digest(given.encode(), expected.encode()):
            return Response("Staff only", 401, {"WWW-Authenticate": 'Basic realm="staff"'})
    return await call_next(request)
'''

if "def staff_only" in code:
    print("Staff password is already added.")
else:
    shutil.copy(app, app.with_name("app_before_phone.py"))
    app.write_text(code.rstrip() + "\n" + LOCK, encoding="utf-8")
    print("Staff password added.")