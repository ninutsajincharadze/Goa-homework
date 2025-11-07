# შექმენი ფუნქცია რომელიც არგუმენტად მიიღებს სახელს და დააბრუნებს ეს სახელი თუ იწყება "ბ" ასოზე

def capital_of_name(name):
    if name[0] == 'B':
        return "The capital of the name is B"
    
name = input("Enter your name: ").capitalize()
print(capital_of_name(name))