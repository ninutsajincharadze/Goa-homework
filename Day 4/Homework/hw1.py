# მომხმარებელს შემოვატანინოთ წინადადება, თუ კენტი იქნება შუა სიმბოლო დავბეჭდოთ, თუ ლუწი იქნება შუა ორი~


text = input("Pick a sentence: ")

if int(len(text)) % 2 == 0 :
    print("The middle terms are - " + text[int((len(text) / 2 - 1)) : int((len(text) / 2 + 1))])
elif int(len(text)) % 2 != 0 :
    print("The middle term is - " + text[int((len(text)) / 2 + 1)])





