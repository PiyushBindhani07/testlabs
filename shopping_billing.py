# Shopping Billing System
# A beginner Python project for calculating a shopping bill.

total = 0
n = int(input("Enter number of products: "))

for i in range(n):
    name = input("Enter product name: ")
    quantity = int(input("Enter quantity: "))
    price = float(input("Enter price per item: "))

    amount = quantity * price
    total = total + amount

    print(name, "- Rs.", round(amount, 2))

print("-------------------------")
print("Final bill: Rs.", round(total, 2))
