# შევქმნათ ფუნქცია, რომელსაც გადაეცემა არგუმენტად სია, ხოლო ეს ფუნქცია დააბრუნებს ამ სიის ჯამს



def sum_of_terms(mylist) :
    sum = 0
    for i in range(len(mylist)) :
        sum += mylist[i]
    print(sum)
    
sum_of_terms([1, 3, 4])
