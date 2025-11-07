


# შექმენი ფუნქცია რომელიც არგუმენტად მიიღებს რიცხვს და დააბრუნებს ლუწია თუ კენტი

def even_or_odd(number):
    if number % 2 == 0 :
        return "Even"
    else:
        return "Odd"

number = int(input("Enter a number: "))
print(even_or_odd(number))

