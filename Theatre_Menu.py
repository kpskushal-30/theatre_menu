# Program to display theatre menu , take order and Display bill
menu={"Plain Popcorn":40,
      "Cheese Popcorn":60,
      "Sandwich":70,
      "Chips":30,
      "Fries":55,
      "Cold Drink":30,
      "Pizza":95}
cart={}
total=0
print("---------MENU---------")
for food,price in menu.items():
    print(f"{food:15} - {price:.2f} Rs")
print("----------------------")


while True:
    order=input("Enter item you want to order (q or Q tp quit): ")
    if order.lower()=="q":
        break
    elif order in menu:
        if order in cart:
            cart[order]+=1
        else:
            cart[order]=1
    else:
        print("Item not Available")
        
    
print("--------Ordered Items---------")
for order,qty in cart.items():
    price=menu[order]
    print(f"{order:15} x {qty} - {price*qty:.2f} Rs")
    total+=price*qty

print("--------------------------")
print(f"Total \t = {total:.2f} Rs")
    
    
