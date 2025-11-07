# შექმენი ორი სია, ერთი ლუწი რიცხვებისთვის მეორე კენტებისთვის, 
# მომხმარებელს შემოატანინე რიცხვი შემდეგ კი ერთიდან ამ რიცხვამდე კენტი რიცხვები დაამატე კენტებისთვის განკუთვნილ სიაში, 
# ლუწები ლუწებისთვის განკუთვნილ სიაში

list_even = []
list_odd = []
i = 0

num = int(input("Pick a number: "))

while i < num :
    if i % 2 == 0:
        list_even.append(i)
    else :
        list_odd.append(i)

    i = i + 1

print(list_odd, list_even)

i += 1