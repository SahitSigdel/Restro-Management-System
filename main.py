# Defining the menu of the resturant
menu = {
    "Burger": 100.99,
    "Pizza": 120.99,
    "Salad": 50.99,
    "Momos": 80.99,
    "Pasta": 90.99,
    "Coke": 180.99,
}
print("Welcome to our restaurant!")
print("Here is our menu:")
print("Burger: 100.99\nPizza: 120.99\nSalad: 50.99\nMomos: 80.99\nPasta: 90.99\nCoke: 180.99")

order_total = 0
# Taking the order from the user
item_1 = input ("Enter the name of the first item you want to order: ")
if item_1 in menu:
    order_total += menu[item_1] 
    print(f"Your item {item_1} has been added to the order.")
else:
    print(f"Sorry, {item_1} is not on the menu.")   

another_order = input("Do you want to order another item? (Yes/No): ").lower()
if another_order == "yes":
    item_2 = input ("Enter the name of the second item you want to order: ")
    if item_2 in menu:
        order_total += menu[item_2] 
        print(f"Your item {item_2} has been added to the order.")
    else:
        print(f"Sorry, {item_2} is not on the menu.")
   
print(f"Your total order amount to pay is: {order_total}")
