"""Order reading: spellings, weights and pack sizes."""
import difflib, re
from fastapi import HTTPException

UNIT = r"(kilograms?|kilos?|kgs?|grams?|gms?|g|litres?|liters?|ltr|ml|l)\b"
MEASURE = re.compile(r"(\d+(?:\.\d+)?)\s*" + UNIT, re.I)
NUMBERS = {"aadha": "0.5", "dedh": "1.5", "dhai": "2.5"}
COUNTS = {"ek": "1", "do": "2", "teen": "3", "char": "4", "chaar": "4", "paanch": "5", "panch": "5", "das": "10"}
SPELLINGS = {"ata": "atta", "aataa": "atta", "shakkar": "sugar", "chinni": "cheeni", "chawl": "chawal",
             "dhal": "dal", "pyaaj": "pyaz", "aaloo": "aloo", "dudhh": "doodh"}
NOT_PRODUCTS = {"bada", "badi", "bade", "chota", "chhota", "chotta", "choti", "wala", "wali", "packet",
                "bottle", "piece", "kilo", "small", "big", "gram", "litre"}


def measure(text):
    """Return (amount in grams or ml, 'g' or 'ml', number typed), or None."""
    found = MEASURE.search(text)
    if not found:
        return None
    number, unit = float(found[1]), found[2].lower()
    if unit.startswith("k"):
        return number * 1000, "g", number
    if unit.startswith("g"):
        return number, "g", number
    return (number, "ml", number) if unit == "ml" else (number * 1000, "ml", number)


def setup(main):
    vocabulary = sorted({w for p in main.PRODUCTS for w in main.words(p[3])})

    def match(item):
        said = {SPELLINGS.get(w, w) for w in main.words(item)}
        found = main.find_products(said)
        if found:
            return found
        for word in list(said):
            if len(word) >= 3 and word.isalpha() and word not in NOT_PRODUCTS:
                said.update(difflib.get_close_matches(word, vocabulary, 1, 0.8))
        return main.find_products(said)

    def split(text):
        """Simple parts such as 'sugar 200kg' are read by code, the rest by the model."""
        text = re.sub(r"\b(aadha|dedh|dhai)\b", lambda m: NUMBERS[m[1].lower()], text, flags=re.I)
        text = re.sub(r"\b(" + "|".join(COUNTS) + r")\b(?=\s*" + UNIT + ")",
                      lambda m: COUNTS[m[1].lower()], text, flags=re.I)
        simple, rest = [], []
        for part in re.split(r",|;|\+|\n|\baur\b|\band\b", text, flags=re.I):
            part = part.strip(" .")
            left = MEASURE.sub(" ", part)
            one = len(MEASURE.findall(part)) == 1 and match(left)
            other_number = re.search(r"\d|\b(" + "|".join(COUNTS) + r")\b", left, re.I)
            if one and not other_number:
                simple.append({"item": part, "quantity": 1})
            elif part:
                rest.append(part)
        return simple, ", ".join(rest)

    def line(entry):
        said, count, size = entry["item"], entry["quantity"], measure(entry["item"])
        choices, problem = [], ""
        for i in match(said):
            name, unit, price, _ = main.PRODUCTS[i]
            quantity = count
            if size:
                amount, kind, number = size
                total = amount * (1 if count == number else count)
                pack = measure(name)
                if unit == "kg" and kind == "g":
                    quantity = total / 1000
                elif pack and pack[1] == kind:
                    quantity = total / pack[0]
                else:
                    problem = f"{name} is sold per {unit}. Please say how many you want."
                    continue
            choices.append({"product": i, "name": name, "unit": unit, "price": price,
                            "quantity": round(quantity, 3)})
        return {"said": said, "quantity": 1 if size else count, "choices": choices,
                "problem": "" if choices else problem}

    main.app.router.routes[:] = [r for r in main.app.router.routes if getattr(r, "path", "") != "/api/read"]

    @main.app.post("/api/read")
    def read(order: main.Text): #type: ignore
        simple, rest = split(order.text)
        try:
            entries = simple + (main.read_order(rest) if rest else [])
        except Exception:
            raise HTTPException(503, "Could not read the order. Check Ollama or call staff.")
        return [line(e) for e in entries]

    changes = [
        ('const choose=c=>{',
         'const choose=c=>{if(c.quantity!=null)l.quantity=c.quantity;if(!(l.quantity<=100)){l.choices=[];'
         'label.textContent="Online orders are limited to 100 "+c.unit+" of "+c.name+'
         '". Press Call staff for a bulk order.";return}'),
        ('if(!(l.quantity>0 && l.quantity<=100))', 'if(!(l.quantity>0))'),
        ('else if(!l.choices.length)', 'else if(l.problem) label.textContent=l.problem;\n      else if(!l.choices.length)'),
    ]
    for old, new in changes:
        if main.CUSTOMER.count(old) != 1:
            raise RuntimeError("reading.py could not find in the order page: " + old)
        main.CUSTOMER = main.CUSTOMER.replace(old, new)