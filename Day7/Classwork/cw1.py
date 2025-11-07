# შემოტანილ რიცხვამდე დავბეჭდოთ ცალკე ლუწების ცალკე კენტების ჯამი

i = 0
sum_even = 0
sum_odd = 0

num = int(input("Pick a number: "))

while i < num :
    if i % 2 == 0 :
        sum_even = sum_even + i
    else :
        sum_odd = sum_odd + i

    i = i + 1
print(sum_even, sum_odd)
