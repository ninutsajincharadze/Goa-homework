# შექმენი სია რომელშიც იქნება მოთავსებული 7 სახელი, შემდეგ კი მიწვდი და დაბეჭდე თითოეული ელემენტი ცალცალკე

list_of_names = []


for i in range(7):
    word = input("Enter a word: ")
    list_of_names.append(word)

for i in range(len(list_of_names)) :
    print(list_of_names[i])
