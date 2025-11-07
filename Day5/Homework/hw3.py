

languages = ["Georgian", "English", "German"]
for i in languages :
    print(i)

for i in "language" :
    print(i)

food = ["pasta", "soup", "cake", "sandwich"]
for i in food :
    print(i)
    if i == "cake":
        break

drinks = ["water", "juice", "coffee", "tea"]
for i in drinks :
    if i == "juice":
        continue
    print(i)


for i in range(10):
    print(i)
else: 
    print("Finished")

name = ["Mari", "Taso", "Natia"]
lastname = ["Jintcharaze", "Javrishvili", "Ramishvili"]

for x in name:
    for y in lastname:
        print(x, y)

for i in [0, 1, 2]:
    pass