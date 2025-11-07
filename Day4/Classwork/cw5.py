# მომხმარებელს შემოატანინე ქულა და დაბეჭდე F თუ ქულა 50ზე ნაკლებია, C თუ 50დან 69მდე იქნება, B თუ იქნება 70 დან 89მდე, A თუ იქნება 90 -100
# ჩათლით, სხვა შემთხვევაში დაწეროს, რომ ქულა არასწორია

score = int(input("What's the score: "))

if score < 50 :
    print("You received an F")
elif score >= 50 and score < 70 :
    print("You received a C")
elif score >= 70 and score < 90 :
    print("You received an B")
elif score >= 90 and score <= 100 :
    print("You received an A")
else :
    print("You have written an invalid score")





