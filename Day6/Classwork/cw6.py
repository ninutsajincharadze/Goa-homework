# მომხმარებელს შემოატანინე სიტყვა და დათვალე რამდენი ბ ასოა შიგნით

word = input("Pick a word: ")
counter = 0

for i in range(len(word)) :
    if word[i] == "b" :
         counter = counter + 1
print(counter)


