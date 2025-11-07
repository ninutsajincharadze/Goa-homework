# შექმენი ფუნქცია რომელიც არგუმენტად მიიღებს პაროლს და დააბრუნებს შეტყობინებას,
# რომ პაროლი უნდა შეიცავდეს მინიმუმ 8 სიმბოლოს თუ მისი სიგრძე ნაკლები იქნება 8-ზე თუარადა მიესალმოს


def length_of_password(password):
    if len(password) >= 8 :
        return "Hello!"
    else:
        return "The password must contain at least 8 characters."
    print(length_of_password(password))
    
password = input("Enter a password: ")
print(length_of_password(password))

