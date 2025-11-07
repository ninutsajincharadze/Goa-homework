

txt = input("Pick a text: ")

if int(len(txt)) % 2 == 0 :
    print("You picked a sentence with even terms and the middle terms are - " + txt[int(len(txt) / 2 - 1) : int(len(txt) / 2 + 1)])
elif int(len(txt)) % 2 != 0 :
    print("You picked a sentence with odd terms and the middle term is - " + txt[int(len(txt) / 2 + 1)])







