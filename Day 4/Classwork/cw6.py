# შეამოწმე წელი თუ არის 5ის ჯერადი
# მომხმარებელს შემოვატანინოთ წელი, თუ ეს წელი გაიყოფა 400ზე, მაშინ ეს წელი არის ნაკიანი
# თუ იყოფა 4ზე, მაგრამ არა 100ზე, მაგ შემთხვევაშიც ნაკიანი
# სხვა შემთხვევაში არ არის ნაკიანი

year = int(input("pick a year: "))

if year % 5 == 0 :
    print("The year can be divided by 5")
if year % 400 == 0 :
    print("That is a common year")
elif year % 4 == 0 and year % 100 != 0 :
    print("That year is a common year")
else:
    print("That is not a common year")


