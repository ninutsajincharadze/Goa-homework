# შექმენი სია რომელშიც იქნება სახელები შემდეგ კი ამ სიიდან ამოშალე ისეთი სახელები რომლებიც იწყება "ა" ასოზე და დაბეჭდე სია

list_of_names = []
i = 0

number_of_names = int(input("How many names would you like to add? "))

while i < number_of_names :
    names = input("Enter a name: ")
    list_of_names.append(names)
    i = i + 1

i = 0

while i < len(list_of_names):
    if list_of_names[i][0] == 'a':
        list_of_names.remove(list_of_names[i])
    i += 1

print(list_of_names)