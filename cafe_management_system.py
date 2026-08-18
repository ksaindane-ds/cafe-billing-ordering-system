menu = {
    "Beverages": {
        "B1" : ("Tea", 20),
        "B2" : ("Coffee", 30),
        "B3" : ("Cold Coffee", 50),
        "B4" : ("Cappuccino", 70),
        "B5" : ("Latte", 80),
        "B6" : ("Hot Chocolate", 90)
    },

    "Snacks": {
        "S1" : ("Veg Sandwich", 60),
        "S2" : ("Cheese Sandwich", 80),
        "S3" : ("Burger", 90),
        "S4" : ("French Fries", 70),
        "S5" : ("Garlic Bread", 85),
        "S6" : ("Momos", 100)
    },

    "Fast Food": {
        "F1" : ("Veg Pizza", 150),
        "F2" : ("Paneer Pizza", 180),
        "F3" : ("Pasta", 130),
        "F4" : ("Noodles", 120)
    },
 
    "Desserts": {
        "D1" : ("Ice Cream", 60),
        "D2" : ("Brownie", 90),
        "D3" : ("Pastry", 70),
        "D4" : ("Chocolate Cake", 110)
    }

}

order = {}

def display_menu():
    print("\n----------- CAFE MENU --------------")

    for category, items in menu.items():
        print(f"\n{category}")
        print("Code   Item Name              Price")
        print("------------------------------------")
        for code, (name, price) in items.items():
            print(f"{code:<6} {name:<20} ₹{price}")
        print("------------------------------------")

def place_order():
    while True:
        code = input("\nEnter Item Code (or '0' to Stop): ").upper()

        if code == "0":
            break

        found = False

        for itmes in menu.values():
            if code in itmes:
                name, price = itmes[code]
                qty = int(input("Enter Quantity: "))
                order[code] = order.get(code, 0) + qty
                print(f"{name} added to Order...")
                found = True
                break
        
        if not found:
            print("Invalid Item Code...")

def final_bill():
    total = 0
    print("\n=============FINAL BILL ==================")
    print("Item Name            Qty   Price   Amount")
    print("------------------------------------------")
    for code, qty in order.items():
        for items in menu.values():
            if code in items:
                name, price = items[code]
                amount = price * qty
                total += amount

                print(f"{name:<20} {qty:<5} ₹{price:<6} ₹{amount}")
                break
    print("------------------------------------------")
    print(f"Total Bill Amount: ₹{total}")
    print("==========================================")

print("========= WELCOME TO OUR CAFE ========= ")

while True:
    print("\n1 -> Show Menu\n2 -> Place Order\n3 -> Show Final Bill\n4 -> Exit")

    choice = int(input("Enter Your Choice: "))

    if choice == 1:
        display_menu()
    elif choice == 2:
        place_order()
    elif choice == 3:
        if not order:
            print("No order placed...")
        else:
            final_bill()
    elif choice == 4:
        print("Thank you! Visit Again...!!")
        break
    else:
        print("Invalid Choice...")
