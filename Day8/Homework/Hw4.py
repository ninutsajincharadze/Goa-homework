# შექმენი ფუნქცია რომელიც არგუმენტად მიიღებს ასაკს და მეტია თუარა 18-ზე



def adult_or_not(age):
    if age >= 18 :
        print("You are an adult.")
    else:
        print("You are underage.")

age = int(input("Enter your age: "))
adult_or_not(age)