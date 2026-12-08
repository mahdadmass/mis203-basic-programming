## Week 08: Campus Cafe Order Desk

**AI Tool Used:** Gemini

**Prompt Used:**
"Write the Campus Cafe Order Desk program in Python with `cafe.py`, `storage.py`, `main.py`, and `data/menu.txt` matching the assignment requirements, and debug edge cases such as duplicate items in one order."

**What did you change?**
I verified the folder structure, tested the edge cases (duplicate item codes in a single order, invalid menu lines, and missing `menu.txt`), and adjusted `load_orders()` so repeated item codes in the same order are summed instead of overwritten.

**Tests:**
1. **Discount boundary (300 TRY vs under 300 TRY):**
   - *Input:* Ordered `15 x Turkish Tea` (`20.00 TRY` each, subtotal `300.00 TRY`). *Result:* Applied 10% discount (`30.00 TRY`), final total `270.00 TRY`.
   - *Input:* Ordered `2 x Latte` + `1 x Turkish Tea` (subtotal `190.00 TRY`). *Result:* Discount `0.00 TRY`, final total `190.00 TRY`.
2. **Persistence across runs:**
   - *Input:* Placed an order in the first run, typed `quit`, ran `python3 main.py` again, and typed `menu`, `history`, and `report`. *Result:* Stock levels stayed updated and previous orders appeared in both `history` and `report`.
3. **Invalid `menu.txt` line & missing file check:**
   - *Input:* Added `Z99|Juice|drink|10|5` to `data/menu.txt`. *Result:* Printed `Skipped line 7: Z99|Juice|drink|10|5` and loaded the valid items without crashing. When `menu.txt` was temporarily renamed, it printed `data/menu.txt not found. Create it first.` and exited cleanly.

**Why three files?**
`cafe.py` defines the data models (`MenuItem` and `Order`) and business rules like stock checks and discounts, `storage.py` handles reading and writing all text files in `data/`, and `main.py` manages the user menu and input loop. Splitting the program into three files keeps each responsibility separate, making the code easier to read, test, and update without breaking unrelated parts.
