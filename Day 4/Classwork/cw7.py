# მომხმარებელს შემოვატანინოთ წინადადება, შემოვატანინოთ 3 რიცხვი, პირველი რიცხვი - slicing startისთვის
# მეორე - slicing endისთვის, მესამე - step

sent = input("Pick a sentence: ")
num1 = int(input("Pick a slicing start: "))
num2 = int(input("Pick a slicing end: "))
num3 = int(input("Pick a step: "))

print(sent[num1 : num2 : num3])
