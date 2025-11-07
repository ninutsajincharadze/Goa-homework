# შექმენი სია რომელშიც იქნება რიცხვები და დაბეჭდე ამ სიიდან მხოლოდ ლუწი რიცხვები

# ჩემი არჩეული რიცხვებით

numbers = [1, 5, 8, 15, 18, 24]
list_even = 0

for i in range(len(numbers)):
    if numbers[i] % 2 == 0 :
        print(numbers[i])


# მომხმარებლის რიცხვებით

list_even = []

for i in range(6):
    nums = input("Enter a number: ")
    if i % 2 == 0:
        list_even.append(i)
print(list_even)