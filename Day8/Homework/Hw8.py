# 1) შექმენი ფუნქცია რომელიც არგუმენტად მიიღებს სიას და შემდეგ დააბრუნებს სიიდან ლუწი რიცხვების ჯამს



def sum_of_evens(mylist):
    sum_even = 0
    for i in range(len(mylist)):
        if mylist[i] % 2 == 0:
            sum_even += mylist[i] 
    return sum_even


print(sum_of_evens([4, 2, 4]))
print(sum_of_evens([1, 5, 2]))