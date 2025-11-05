print("🛍️ Welcome to your Shopping Spree Tracker!")
item1 = float(input("Enter price of item 1: "))
item2 = float(input("Enter price of item 2: "))
item3 = float(input("Enter price of item 3: "))
total = item1 + item2 + item3
budget = float(input("Enter your budget: "))
balance = budget - total
print("Your total spending is:", total)
print("Remaining balance:", balance)
print("Status:", "Within budget ✅" if balance >= 0 else "Over budget ❌")
