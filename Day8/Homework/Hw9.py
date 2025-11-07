# 2) შექმენი ფუნქცია რომელიც არგუმენტად მიიღებს სიას და შემდეგ დააბრუნებს სიიდან კენტი რიცხვების ჯამს

def sum_of_odds(mylist):
    sum_odds = 0
    for i in range(len(mylist)):
        if mylist[i] % 2 != 0:
            sum_odds += mylist[i]
    return sum_odds

print(sum_of_odds([1, 5, 12]))
print(sum_of_odds([3, 7, 15]))