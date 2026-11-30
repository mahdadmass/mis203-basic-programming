## Week 7 Lab Note
- **Test run:** Ran `sell` on `B02` with a quantity higher than its current stock (`5`) and verified that it blocked the sale.
- **Change after testing:** Added a check (`qty <= 0`) in `sell` and `restock` so zero or negative quantities are rejected.
