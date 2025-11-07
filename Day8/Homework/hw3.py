# შექმენი ფუნქცია რომელიც არგუმენტად მიიღებს რიცხვს და დააბრუნებს დადებითია თუ უარყოფითი

def positive_or_negative(num):
    if num > 0 :
        print("The number is positive")
    else:
        print("The number is negative")

num = int(input("Enter a number: "))
positive_or_negative(num)