import sys
import os

sys.path.append(
    os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
)

from database.database import search_item, update_quantity
from logic.logics import calculate_discount,GST_Calculation



def main():
    try:
        item_name = input("Enter product name: ").strip()

        item = search_item(item_name)

        if item is None:
            print("Product not found")
            return

        # Tuple unpacking
        item_id, name, qty, price = item

        print("\nProduct Details")
        print("----------------")
        print("Item ID:", item_id)
        print("Item Name:", name)
        print("Available Quantity:", qty)
        print("Price:", price)

        if qty <= 0:
            print("Insufficient items")
            return

        print("\nPayment Options:")
        print("1. COD")
        print("2. Card (Credit/Debit - X Bank)")
        print("3. UPI")

        choice = input("Choose payment mode (COD / Card / UPI): ")

        discount, final_price = calculate_discount(price, choice)
        Final_Bill_Amount=GST_Calculation(final_price)

        print("\nBilling Details")
        print("----------------")
        print("Original Price:", price)
        print("Discount:", discount)
        print("CGST:3.30%","SGST:3.30%",sep="\n")
        print("Final Price:", Final_Bill_Amount)

        confirm = input("\nConfirm order? (yes/no): ").lower()

        if confirm == "yes":
            update_quantity(item_id, qty - 1)
            print("Order placed successfully!")
        else:
            print("Order cancelled")

    except ValueError as ve:
        print("Error:", ve)

    except Exception as e:
        print("Unexpected error:", e)


if __name__ == "__main__":
    main()
