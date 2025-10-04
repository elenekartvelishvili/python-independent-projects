
menu={
"pizza":3.00,
"nachos":4.50,
"popcorn":6.00,
"fries":2.50,
"chips":1.00,
"pretzel":3.50,
"soda":3.00,
"lemonade":4.25
 }

cart=[]
total=0
print("-----------MENU------------")
for key,value in menu.items():
    print(f"{key:>10} price is  $ {value:.2f} ")

print("-------------------------------------")

while True:
    food=input("Dear Customer enter what you would like to purchase (press q to quit): ").lower()
    if food == "q":
        break
    elif food not in menu:
        print("Sorry, that's not a valid option")
    elif food in menu:
        total+=menu[food]
        cart.append(food)


print()
print('------YOUR CART------')
for item in cart:
    print(item,end=' ')


print()
print(f"Dear Customer your total is: {total}")