#საკლასოები შენით


# შემოტანილ რიცხვამდე დავბეჭდოთ ცალკე ლუწების ცალკე კენტების ჯამი


sum_odd = 0
sum_even = 0
number = int(input("Pick a number: "))

for i in range(number) :
    if i % 2 == 0 :
        sum_even = sum_even + i
    else:
        sum_odd = sum_odd + i

print(sum_even)
print(sum_odd)

