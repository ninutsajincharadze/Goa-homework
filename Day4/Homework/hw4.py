# მომხმარებელს შემოვატანინებ სიტყვებს და თუ სურვილი აქვს დავბეჭდავ კენტი რაოდენობის ასოებია თუ ლუწი

word1 = input("Pick a word: ")
word2 = input("Pick a second word: ")
word3 = input("And a third one: ")


x = input("Would you like to know if there are even or odd number of letters in each one of your words? ").lower()


if x == "yes" :
    if int(len(word1)) % 2 == 0 :
        print("There is an even number of letters in your first word")
    elif int(len(word1)) % 2 != 0 :
        print("There is an odd number of letters in first your word")

    if int(len(word2)) % 2 == 0 :
        print("There is an even number of letters in your second word")
    elif int(len(word2)) % 2 != 0 :
        print("There is an odd number of letters in your second word")

    if int(len(word3)) % 2 == 0 :
        print("There is an even number of letters in your third word")
    elif int(len(word3)) % 2 != 0 :
        print("There is an odd number of letters in your third word")
elif x == "no" :
    print("All good")
else :
    print("Please type either yes or no")



# თუ სამივე სიტყვაში კენტი რაოდენობის ასოებია, დავბეჭდავ რომ ყველა კენტია, თუ ყველა ლუწია - ლუწს შესაბამისად, თუ არ ემტხვევა - 
# ზოგი კენტია ზოგი ლუწი

y = input("would you like to know if all the words contain odd or even numbers? or if they contain different ones? ").lower()


if y == "yes" :
    if len(word1) % 2 != 0 and len(word2) % 2 != 0 and len(word3) % 2 != 0 :
        print("All of the words you picked contain an odd number of letters")
    elif len(word1) % 2 == 0 and len(word2) % 2 == 0 and len(word3) % 2 == 0 :
        print("All of the words you picked contain an even number of letters")
    else :
        print("Some of your words contain an even number of letters, some - odd")
elif y == "no" :
    print("All good")
else :
    print("Please type either yes or no")

# დავბეჭდავ კენტი სიტყვების შუა ასოს და ლუწი სიტყვების შუა ორს

z = input("Would you like to know the middle letters of your words? ").upper()


if z == "YES" :
    if int(len(word1)) % 2 != 0 :
        print("The middle letter of your first word is - " + word1[int(int(len(word1) / 2))])
    elif int(len(word1)) % 2 == 0 :
        print("The two middle letters of your first word are - " + word1[int(len(word1) / 2 - 1) : int(len(word1) / 2 + 1)])

    if int(len(word2)) % 2 != 0 :
        print("The middle letter of your second word is - " + word2[int(int(len(word2) / 2))])
    elif int(len(word2)) % 2 == 0 :
        print("The two middle letters of your second word are - " + word2[int(len(word2) / 2 - 1) : int(len(word2) / 2 + 1)])

    if int(len(word3)) % 2 != 0 :
        print("The middle letter of your third word is - " + word3[int(int(len(word3) / 2))])
    elif int(len(word3)) % 2 == 0 :
        print("The two middle letters of your third word are - " + word3[int(len(word3) / 2 - 1) : int(len(word3) / 2 + 1)])
elif z == "NO" :
    print("Okay")
else :
    print("Please type either yes or no")
