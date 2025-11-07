# მომხმარებელს შემოვატანინოთ სახელი და ასო, შემდეგ დავბეჭდოთ ეს ასო არის სახელში თუ არა

name = input("Pick a name: ")
letter = input("Pick a letter: ")

is_letter_included = False

for i in range(len(name)) :
    print(name[i])
    if name[i] == letter :
        is_letter_included = True

print(is_letter_included)









