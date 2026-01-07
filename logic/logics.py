def calculate_discount(price, payment_mode):
    
    # As per Payment mode:  discount will calculate 
    
    payment_mode = payment_mode.lower()

    if payment_mode == "cod":
        discount = 0

    elif payment_mode == "card":
        discount = price * 0.15   # 15%

    elif payment_mode == "upi":
        discount = price * 0.06   # 6%

    else:
        raise ValueError("Invalid payment mode")

    final_price = price - discount
    return discount, final_price

def GST_Calculation(final_price):
     Final_Bill_Amount=final_price-(final_price*(3.5/100))-(final_price*(3.5/100))
     return Final_Bill_Amount
