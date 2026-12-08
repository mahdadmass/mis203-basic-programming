from cafe import CATEGORIES, Order
from storage import load_menu, save_menu, append_order, load_orders, write_report

try:
    menu = load_menu()
except FileNotFoundError:
    print("data/menu.txt not found. Create it first.")
    raise SystemExit

print(f"Campus Cafe Order Desk - {len(menu)} items loaded")

while True:
    cmd = input("\nmenu / order / history / report / quit: ").strip().lower()

    if cmd == "menu":
        for item in menu.values():
            print(item)

    elif cmd == "order":
        customer = input("Customer name: ").strip()
        if not customer:
            print("Customer name cannot be empty.")
            continue

        order_id = len(load_orders()) + 1
        order = Order(order_id, customer)

        while True:
            code = input("Item code (or done): ").strip().upper()
            if code == "DONE":
                break
            if code not in menu:
                print("Unknown code.")
                continue

            try:
                qty = int(input("Quantity: "))
            except ValueError:
                print("Enter a whole number.")
                continue

            if qty < 1:
                print("Quantity must be at least 1.")
                continue

            item = menu[code]
            if not order.add(item, qty):
                print(f"Not enough stock. Available: {item.stock}")
                continue

            print(f"Added: {qty} x {item.name}")

        if not order.lines:
            print("Order cancelled (no items).")
        else:
            print(order.receipt())
            append_order(order)
            save_menu(menu)

    elif cmd == "history":
        orders = load_orders()
        if not orders:
            print("No orders yet.")
        else:
            for order_id, customer, items, total in orders:
                print(f"{order_id} | {customer} | {sum(items.values())} items | {total:.2f} TRY")

    elif cmd == "report":
        orders = load_orders()
        count = len(orders)
        revenue = sum(o[3] for o in orders)
        avg = revenue / count if count > 0 else 0.0

        sold = {}
        by_cat = {cat: 0 for cat in CATEGORIES}
        for _, _, items, _ in orders:
            for code, qty in items.items():
                sold[code] = sold.get(code, 0) + qty
                if code in menu:
                    by_cat[menu[code].category] += qty

        if sold:
            best = max(sold, key=sold.get)
            best_name = menu[best].name if best in menu else best
            best_text = f"{best_name} ({sold[best]})"
        else:
            best_text = "none"

        low = [f"{i.name} ({i.stock})" for i in menu.values() if i.stock < 5]
        low_text = ", ".join(low) if low else "none"

        lines = [
            f"Orders: {count}",
            f"Revenue: {revenue:.2f} TRY",
            f"Average order: {avg:.2f} TRY",
            f"Best seller: {best_text}",
            "Items sold by category:",
        ]
        for cat in CATEGORIES:
            lines.append(f"  {cat}: {by_cat[cat]}")
        lines.append(f"Low stock: {low_text}")

        for line in lines:
            print(line)
        write_report(lines)
        print("Report saved to data/report.txt")

    elif cmd == "quit":
        print("Goodbye.")
        break

    else:
        print("Unknown command.")
