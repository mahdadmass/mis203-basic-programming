from pathlib import Path
from cafe import MenuItem, CATEGORIES

DATA = Path(__file__).resolve().parent / "data"


def load_menu():
    menu = {}
    with open(DATA / "menu.txt", "r", encoding="utf-8") as f:
        for n, raw in enumerate(f, 1):
            line = raw.strip()
            if not line:
                continue
            parts = line.split("|")
            if len(parts) != 5:
                print(f"Skipped line {n}: {line}")
                continue
            code, name, category, price_s, stock_s = [p.strip() for p in parts]
            category = category.lower()
            if category not in CATEGORIES:
                print(f"Skipped line {n}: {line}")
                continue
            try:
                price = float(price_s)
                stock = int(stock_s)
            except ValueError:
                print(f"Skipped line {n}: {line}")
                continue
            code = code.upper()
            menu[code] = MenuItem(code, name, category, price, stock)
    return menu


def save_menu(menu):
    DATA.mkdir(parents=True, exist_ok=True)
    with open(DATA / "menu.txt", "w", encoding="utf-8") as f:
        for item in menu.values():
            f.write(item.to_line() + "\n")


def append_order(order):
    DATA.mkdir(parents=True, exist_ok=True)
    with open(DATA / "orders.txt", "a", encoding="utf-8") as f:
        f.write(order.to_line() + "\n")


def load_orders():
    path = DATA / "orders.txt"
    if not path.exists():
        return []
    orders = []
    with open(path, "r", encoding="utf-8") as f:
        for raw in f:
            line = raw.strip()
            if not line:
                continue
            parts = line.split("|")
            if len(parts) != 4:
                continue
            order_id, customer, items_s, total = parts
            items = {}
            if items_s:
                for pair in items_s.split(","):
                    code, qty = pair.split(":")
                    code = code.strip().upper()
                    items[code] = items.get(code, 0) + int(qty)
            orders.append((int(order_id), customer, items, float(total)))
    return orders


def write_report(lines):
    DATA.mkdir(parents=True, exist_ok=True)
    with open(DATA / "report.txt", "w", encoding="utf-8") as f:
        for line in lines:
            f.write(line + "\n")
