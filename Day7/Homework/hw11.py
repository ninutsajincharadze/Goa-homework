# შექმენი სია რომელშიც იქნება სახელები შემდეგ კი ამ სიიდან ამოშალე ისეთი სახელები რომლებიც იწყება "ა" ასოზე და დაბეჭდე სია

list_of_names = []

number_of_names = int(input("How many names would you like to add to the list? "))

for i in range(number_of_names):
     input_names = input("Enter a name: ").lower()
     list_of_names.append(input_names)

for i in range(len(list_of_names) - 1):
     if list_of_names[i][0] == 'a':
          list_of_names.remove(list_of_names[i])

print(list_of_names)




