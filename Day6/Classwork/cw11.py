# შემოტანილ რიცხვამდე დავბეჭდოთ ცალკე ლუწების ცალკე კენტების ჯამი

num = int(input("Pick a number: "))
sum_even = 0
sum_odd = 0

for i in range(num) :
    if i % 2 == 0:
        sum_even = sum_even + i
    else :
        sum_odd = sum_odd + i

print("The sum of the even numbers is " + str(sum_even))
print("The sum of the odd numbers is " + str(sum_odd))