
# მომხმარებელს შევეკითხოთ 2 რიცხვი, შემდეგ ორი რიცხვი და რა მოქმედება სურს რომ შესრულდეს ამ რიცხვებს შორის,
# მომხმარებლის სურვილიდან გამომდინარე შევასრულოთ შესაბამისი მოქმედება


num1 = int(input("Pick a number: "))
num2 = int(input("Pick another number: "))

ask = input("What mathematical operation do you want to perform? +, -, /, *: ")

if ask == "+" :
    print(str(num1) + " + " + str(num2) + " = " + str(num1 + num2))
elif ask == "-" :
    print(str(num1) + " - " + str(num2) + " = " + str(num1 - num2))
elif ask == "/" :
    print(str(num1) + " / " + str(num2) + " = " + str(num1 / num2))
elif ask == "*" :
    print(str(num1) + " * " + str(num2) + " = " + str(num1 * num2))
else:
    print("Choose a valid operation")
