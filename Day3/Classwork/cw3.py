# მომხმარებელს შემოვაყვანინოთ რეგისტრაციის სახელი, პაროლი, მეილი, ამის შემდეგ შემოვატანინოთ ავტორიზაციის მეილი და პაროლი. 
# თუ ანგარიშზე შესვლის დროს რეგისტრაციის მონაცემებს დაემთხვევა ავტორიზაციის მონაცემები, შევუშვათ ანგარიშზე
# თუ არ დაემთხვა, არ შევუშვათ

print("You need to sign up")

reg_name = input("Pick a username: ")
reg_password = input("Choose a password: ")
reg_email = input("Type your Email address: ")

print("You can now log into your account")

log_email = input("Type your email address: ")
log_password = input("Type your password: ")


if reg_password == log_password and reg_email == log_email :
    print("Log-in has been successful")
else:
    print("Wrong password or email")

    # ინდენტაცია = კიდედან მანძილი
    # If statement
    # დეკლალირება

























