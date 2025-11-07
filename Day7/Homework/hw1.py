# Python lists, Module 5 quiz

list_names = []


for i in range(5):
    names = input("Enter a name: ").capitalize()
    list_names.append(names)
    print(list_names)

list_names[4] = "Abby"
print(list_names)


word1 = input("Enter a word: ")
word2 = input("Enter a different word: ")

list_names[1:3] = [word1, word2]
print(list_names)

list_names.insert(3, "Rose")