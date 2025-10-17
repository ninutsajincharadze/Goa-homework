# მომხმარებელს შემოვატანინოთ თავისი და მშობლის ასაკები, თუ მშობლის ასაკი ორჯერ მეტია, დავბეჭდოთ, რომ ორჯერ მეტია, სხვა
# შემთხვევაში არაა ორჯერ მეტი

user_age = int(input("Type your age: "))
parent_age = int(input("Type your parents age: "))

double_user_age = user_age * 2

if parent_age == double_user_age :
    print("Your parent is twice as old as you")
else:
    print("Your parent is not exactly twice as old as you")





