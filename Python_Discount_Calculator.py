# Creating a discount calculator:
print("Customer: What is the discount offer?")
budget=float(input("Shopkeeper: Enter your budget in dollar:"))
if budget>=100 and budget<500:
    print("you will get discount of 5%")
    a=budget*0.05
    print("and your final price will be :",budget-a)
elif budget>=500 and budget<1000:
    print("you will get discount of 10%")
    b=budget*0.10
    print("and your final price will be :",budget-b)
elif budget<100:
    print("No Discount")
else:
    print("your discount is 15%")
    c=budget*0.15
    print("and your final price will be:",budget-c)            