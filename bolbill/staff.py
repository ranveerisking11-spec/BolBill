import sqlite3
from pathlib import Path

DATABASE = Path(__file__).with_name("bolbill.db")

if not DATABASE.exists():
    print("No orders yet.")
    raise SystemExit

connection = sqlite3.connect(DATABASE)
pending = connection.execute(
    "SELECT id, items, total FROM orders WHERE status = 'pending'").fetchall()
if not pending:
    print("No pending orders.")
for number, items, total in pending:
    print(f"\nOrder #{number} (Rs {total:.2f})\n{items}")

if pending:
    ready = input("\nOrder number that is ready (Enter to skip): ").strip()
    if ready.isdigit():
        with connection:
            changed = connection.execute(
                "UPDATE orders SET status = 'ready' "
                "WHERE id = ? AND status = 'pending'", (int(ready),)).rowcount
        print("Marked ready." if changed else "No such pending order.")
connection.close()