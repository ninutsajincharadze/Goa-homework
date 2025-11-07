# შექმენი ორი სია, ერთი ლუწი რიცხვებისთვის მეორე კენტებისთვის, 
# მომხმარებელს შემოატანინე რიცხვი შემდეგ კი ერთიდან ამ რიცხვამდე კენტი რიცხვები დაამატე კენტებისთვის განკუთვნილ სიაში, 
# ლუწები ლუწებისთვის განკუთვნილ სიაში

list_odd = []
list_even = []

num = int(input("Enter a number: "))

for i in range(num) :
    if i % 2 == 0 :
        list_even.append(i)
    else :
        list_odd.append(i)


print("The odd numbers are " + str(list_odd))
print("The even numbers are " + str(list_even))
