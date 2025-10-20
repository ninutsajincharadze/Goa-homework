#მომხმარებელს შემოვაყვანინოთ 3 რიცხვი და გავარკვიოთ რომელია მაქსიმალური

num1 = input("Pick a number: ")
num2 = input("Pick a second number: ")
num3 = input("Pick a third number: ")

if int(num1) > int(num2) and int(num1 > num3) :
    print(num1 + " is the biggest number you picked")
elif int(num2 > num1) and int(num2 > num3) :
    print(num2 + " is the biggest number you picked")
elif int(num3 > num1) and int(num3 > num2) :
    print(num3 + " is the biggest number you picked")



