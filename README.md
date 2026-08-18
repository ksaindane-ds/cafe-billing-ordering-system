# ☕ Cafe Billing & Ordering System

A simple **console-based Cafe Billing & Ordering System developed using Python**. The application allows users to view a categorized cafe menu, place orders using item codes, specify quantities, and generate a final bill.

## 📌 Features

* Display categorized cafe menu
* Beverage, snack, fast-food, and dessert items
* Item-code based ordering
* Quantity selection
* Order management
* Item-code validation
* Automatic amount calculation
* Final bill generation
* Total bill calculation
* Menu-driven console interface

## 🛠️ Technologies Used

* **Python**
* **Dictionaries**
* **Functions**
* **Loops**
* **Conditional Statements**

## 🍽️ Menu Categories

The cafe menu contains four categories:

* **Beverages**
* **Snacks**
* **Fast Food**
* **Desserts**

Each menu item contains:

```text
Item Code
Item Name
Price
```

Example:

```text
B1  Tea            ₹20
B2  Coffee         ₹30
B3  Cold Coffee    ₹50
```

## ⚙️ How It Works

The application provides a menu-driven interface:

```text
1 -> Show Menu
2 -> Place Order
3 -> Show Final Bill
4 -> Exit
```

### Show Menu

Displays all available cafe items grouped by category along with their item codes and prices.

### Place Order

Users enter an item code and quantity.

The application:

1. Checks whether the item code exists.
2. Identifies the selected item.
3. Accepts the required quantity.
4. Adds the item to the order.
5. Combines quantities when the same item is ordered multiple times.

Users can enter `0` to stop placing an order.

### Final Bill

The application calculates the amount for each ordered item using:

```text
Amount = Price × Quantity
```

It then displays:

* Item name
* Quantity
* Unit price
* Item amount
* Total bill amount

## 🧾 Example Bill

```text
============= FINAL BILL ==================
Item Name            Qty   Price   Amount
------------------------------------------
Tea                  2     ₹20     ₹40
Burger               1     ₹90     ₹90
------------------------------------------
Total Bill Amount: ₹130
============================================
```

## 🚀 How to Run

1. Make sure Python is installed.
2. Clone this repository.
3. Open the project directory.
4. Run the Python program:

```bash
python cafe_billing.py
```

## 🎯 Learning Outcomes

This project demonstrates practical use of:

* Python dictionaries
* Functions
* Loops
* Conditional statements
* User input handling
* Data validation
* Order management
* Basic calculations
* Formatted console output

## 👨‍💻 Author

**Krushna Saindane**

Computer Engineering Student | Python | SQL | Data & Machine Learning
