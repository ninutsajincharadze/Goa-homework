


# grocery_list1 = ["bread", "milk", "wheat", "chocolate"]
# grocery_list1.append("tea")
# print(grocery_list1)

# grocery_list1.insert(1, "coffee")
# print(grocery_list1)

# grocery_list2 = ["pasta", "mustard", "grapes", "tomatoes"]
# grocery_list1.extend(grocery_list2)
# print(grocery_list1)


grocery_list1 = []
grocery_list2 = []

amount = int(input("How many items do you need from the first store? "))

i = 0
total_price1 = 0

for i in range(amount):
    product = input("What would you like to buy? ").capitalize()
    price1 = float(input("How much does it cost? "))
    grocery_list1.append(product)
    total_price1 = total_price1 + price1
i = i + 1
print("Your shopping list for the first store is " + str(grocery_list1))

amount2 = int(input("How many things do you have to buy at the pharmacy? "))
total_price2 = 0


for i in range(amount2) :
    things = input("What do you need? ").capitalize()
    price2 = float(input("How much does it cost? "))
    grocery_list2.append(things)
    total_price2 = total_price2 + price2
print("Your shopping list for the pharmacy is " + str(grocery_list2))


answer = input("Would you like to see the full list and total price? ")

if answer == 'yes' :
    grocery_list1.extend(grocery_list2)
    print("Your shopping list is " + str(grocery_list1) + " and your total is " + str(total_price1 + total_price2))
elif answer == "no" :
    print("Ok")
else :
    print("Please type yes or no")
