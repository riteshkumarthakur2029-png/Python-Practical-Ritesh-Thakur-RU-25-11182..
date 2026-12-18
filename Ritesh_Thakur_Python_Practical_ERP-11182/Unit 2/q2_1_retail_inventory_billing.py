"""Unit 2 - Retail inventory and billing application."""
from datetime import datetime
import billing_utils as bu

INVENTORY = {
    "P101": {"name": "Notebook", "price": 60.0, "stock": 30, "category": "Stationery"},
    "P102": {"name": "Pen Pack", "price": 40.0, "stock": 40, "category": "Stationery"},
    "P103": {"name": "USB Drive", "price": 450.0, "stock": 12, "category": "Electronics"},
    "P104": {"name": "Headphones", "price": 900.0, "stock": 8, "category": "Electronics"},
}

def show_inventory():
    print("\nCODE   PRODUCT          PRICE    STOCK")
    for code, item in INVENTORY.items():
        print(f"{code:<6} {item['name']:<16} ₹{item['price']:<7.2f} {item['stock']}")

def main():
    cart = []
    print("===== RETAIL INVENTORY & BILLING =====")
    while True:
        show_inventory()
        code = input("\nEnter product code (or DONE to checkout): ").strip().upper()
        if code == "DONE":
            break
        if code not in INVENTORY:
            print("Unknown product code.")
            continue
        try:
            quantity = int(input("Enter quantity: "))
            if quantity <= 0:
                print("Quantity must be positive.")
            elif quantity > INVENTORY[code]["stock"]:
                print("Insufficient stock.")
            else:
                item = INVENTORY[code]
                cart.append({"code": code, "name": item["name"], "price": item["price"],
                             "quantity": quantity, "category": item["category"]})
                item["stock"] -= quantity
                print("Added to cart.")
        except ValueError:
            print("Enter quantity as a whole number.")

    if not cart:
        print("Cart is empty. No bill generated.")
        return

    subtotal = sum(row["price"] * row["quantity"] for row in cart)
    discount = bu.calculate_discount(subtotal)
    taxable = subtotal - discount
    gst = bu.calculate_gst(taxable)
    total = bu.round_grand_total(taxable + gst)
    categories = {row["category"] for row in cart}

    print("\n" + "=" * 48)
    print("                 RETAIL INVOICE")
    print("Date:", datetime.now().strftime("%d-%m-%Y %H:%M"))
    print("-" * 48)
    for row in cart:
        amount = row["price"] * row["quantity"]
        print(f"{row['name']:<18} {row['quantity']:>3} x ₹{row['price']:<7.2f} ₹{amount:>8.2f}")
    print("-" * 48)
    print(f"{'Subtotal':<30} ₹{subtotal:>8.2f}")
    print(f"{'Discount':<30} ₹{discount:>8.2f}")
    print(f"{'GST (18%)':<30} ₹{gst:>8.2f}")
    print(f"{'GRAND TOTAL':<30} ₹{total:>8.2f}")
    print("Categories purchased:", ", ".join(sorted(categories)))
    print("=" * 48)

if __name__ == "__main__":
    main()
