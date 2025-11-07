
num = int(input("Pick a number: "))
sum_even = 0
sum_odd = 0

for i in range(num):
    if i % 2 == 0 :
        sum_even = sum_even + i
    else:
        sum_odd = sum_odd + i

print(sum_odd)
print(sum_even)












