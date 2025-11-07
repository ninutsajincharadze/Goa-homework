# მომხმარებელს შემოატანინე სიტყვა და დათვალე რამდენი ბ ასოა შიგნით

word = input("Pick a word: ")
counter = 0
i = 0

while i < len(word) :
    if word[i] == "b":
        counter = counter + 1
        
    i = i + 1
print(counter)


