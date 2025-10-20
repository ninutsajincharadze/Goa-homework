# მომხმარებელს შემოვატანინოთ წინადადება, თუ კენტი იქნება შუა სიმბოლო დავბეჭდოთ, თუ ლუწი იქნება შუა ორი~

sent = input("pick a sentence: ")

if (len(sent)) % 2 == 0 :
    print(sent[int(len(sent) / 2 - 1 ) : int(len(sent) / 2 + 1)])
if(len(sent)) % 2 != 0 :
    print(sent[int(len(sent) / 2 + 1)])

# დავალებად მსგავსები


