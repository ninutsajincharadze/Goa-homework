# შექმენი სია სადაც იქნება რიცხვები და დაბეჭდე ამ სიიდან მხოლოდ კენტი რიცხვების ჯამი

list_nums = []
sum_odd = 0

for i in range(4):
    num_of_list = int(input("Enter a number: "))
    list_nums.append(num_of_list)
print(list_nums)

for i in range(4) :
    if list_nums[i] % 2 != 0 :
        sum_odd += list_nums[i]
print("The sum of the odd terms is " + str(sum_odd))
