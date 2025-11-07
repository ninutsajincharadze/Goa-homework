# შემოატანინე რიცხვი შემდეგ 1დან იმ რიცხვამდე დაბეჭდე მხოლოდ ლუქი რიცხვების ჯამი

num = int(input("Pick a number: "))
sum = 0

for i in range(1, num) :
    if i % 2 == 0 :
        sum = sum + i
print(sum)