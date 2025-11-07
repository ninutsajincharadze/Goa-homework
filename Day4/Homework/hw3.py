


user_name = input("Please pick a username: ")
print("Your password will be the three middle letters if you picked an odd-numbered one, and four middles if you picked even ")


log_in_user = input("Please type your username to log in: ")
log_in_password = input("Please type your password to log in: ")

if len(user_name) % 2 == 0 :
    password = user_name[len(user_name) // 2 - 2 : len(user_name) // 2 + 2]
    print(password)
elif len(user_name) % 2 != 0 :
    password = user_name[len(user_name) // 2 - 1 : len(user_name) // 2 + 2]
    print(password)

if user_name == log_in_user and log_in_password == password :
    print("Log-in successfull!")
elif user_name != log_in_user and log_in_password == password :
    print("You typed your username incorrectly")
elif user_name == log_in_user and log_in_password != password :
    print("You typed your password incorectly")
elif user_name != log_in_user and log_in_password != password :
    print("You typed your username and password incorrectly")















