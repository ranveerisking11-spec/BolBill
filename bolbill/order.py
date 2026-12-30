import json, re, sqlite3, urllib.request
from pathlib import Path

DATABASE = Path(__file__).with_name("bolbill.db")

# (name, unit, price, words customers use). Sample prices only.
PRODUCTS = [
    ("Sugar", "kg", 45, "sugar cheeni chini"),
    ("Surf Excel 500g", "packet", 75, "surf"),
    ("Surf Excel 1kg", "packet", 140, "surf"),
    ("Atta", "kg", 40, "atta aata flour"),
    ("Rice", "kg", 60, "rice chawal"),
    ("Toor dal", "kg", 150, "dal daal"),
    ("Salt 1kg", "packet", 28, "salt namak"),
    ("Mustard oil 1L", "bottle", 170, "oil tel"),
    ("Tea 250g", "packet", 130, "tea chai"),
    ("Milk 500ml", "packet", 33, "milk doodh"),
]

SCHEMA = {"type": "object", "required": ["items"], "properties": {
    "items": {"type": "array", "items": {
        "type": "object", "required": ["item", "quantity"],
        "properties": {"item": {"type": "string"},
                       "quantity": {"type": "number"}}}}}}

SYSTEM = ("Split a Hindi/English shop order into items. In 'item', copy the "
          "customer's own words, including size words like bada or chota. "
          "Never replace or translate a product. "
          "ek=1, do=2, teen=3, aadha=0.5, dedh=1.5, dhai=2.5. "
          "Example: 'ek chota Surf packet' gives item 'chota Surf packet', "
          "quantity 1.")


def read_order(text):
    body = {"model": "qwen2.5:3b", "stream": False, "format": SCHEMA,
            "options": {"temperature": 0},
            "messages": [{"role": "system", "content": SYSTEM},
                         {"role": "user", "content": text}]}
    request = urllib.request.Request("http://localhost:11434/api/chat",
                                     json.dumps(body).encode(),
                                     {"Content-Type": "application/json"})
    with urllib.request.urlopen(request) as response:
        content = json.load(response)["message"]["content"]
    return json.loads(content)["items"]


def words(text):
    return set(re.findall(r"[a-z0-9]+", text.lower()))


def find_products(said):
    matches = [p for p in PRODUCTS if said & words(p[3])]
    if len(matches) > 1:
        if said & {"bada", "big", "1kg"}:
            return [p for p in matches if "1kg" in p[0]]
        if said & {"chota", "small", "500g"}:
            return [p for p in matches if "500g" in p[0]]
    return matches


def choose(said, matches):
    print(f"Which one for '{said}'?")
    for number, product in enumerate(matches, 1):
        print(f"  {number}. {product[0]} (Rs {product[2]})")
    answer = input("Type the number: ").strip()
    if answer.isdigit() and 1 <= int(answer) <= len(matches):
        return matches[int(answer) - 1]
    return None


def make_bill(entries):
    total, questions, lines = 0, [], []
    for entry in entries:
        matches = find_products(words(entry["item"]))
        quantity = entry["quantity"]
        if len(matches) > 1:
            matches = [choose(entry["item"], matches)]
            matches = [p for p in matches if p]
            if not matches:
                questions.append(f"Call staff about '{entry['item']}'.")
                continue
        if not matches:
            questions.append(f"'{entry['item']}' is not in our list.")
        elif quantity <= 0:
            questions.append(f"How much {matches[0][0]}?")
        else:
            name, unit, price, _ = matches[0]
            total += quantity * price
            line = f"{name}: {quantity} {unit}"
            lines.append(line)
            print(f"{line} = Rs {quantity * price:.2f}")
    print(f"Total so far: Rs {total:.2f}")
    for question in questions:
        print("Question:", question)
    return lines, total


def save_order(lines, total):
    connection = sqlite3.connect(DATABASE)
    with connection:
        connection.execute("CREATE TABLE IF NOT EXISTS orders "
                           "(id INTEGER PRIMARY KEY, items TEXT, total REAL, "
                           "status TEXT DEFAULT 'pending')")
        cursor = connection.execute(
            "INSERT INTO orders (items, total) VALUES (?, ?)",
            ("\n".join(lines), total))
    connection.close()
    return cursor.lastrowid


while True:
    order = input("\nOrder (or press Enter to quit): ").strip()
    if not order:
        break
    lines, total = make_bill(read_order(order))
    if lines and input("Confirm these items? (y/n): ").strip().lower() == "y":
        print(f"Order #{save_order(lines, total)} sent to staff.")
    else:
        print("Nothing sent.")