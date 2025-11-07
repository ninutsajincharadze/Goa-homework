# შემოატანინე სიტყვა, თუ მასში a ერზე მეტია და სიტყვის სიგრძე არ აღემატება 6, დაბეჭდე სწორია

text = input("Pick a word: ")
i = 0
count_a = 0

if len(text) > 6 :
    print("Incorrect")
else:
    while i < len(text) :
        if text[i] == "a" :
            count_a = count_a + 1
        i = i + 1
        
    if count_a > 1 :
         print("Correct")
    else :
        print("Incorrect")

        