# შექმენი სია სადაც იქნება რიცხვები და დაბეჭდე ამ სიიდან მხოლოდ ლუწი რიცხვების ჯამი

list_num = [3, 7, 8, 12]
sum_even = 0


for i in range(len(list_num)) :
    if list_num[i] % 2 == 0 :
        sum_even += list_num[i]


print(sum_even)
        

