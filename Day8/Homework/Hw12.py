# 5) შექმენი ჯეირანის სათამაშო ფუნქცია რომელიც მიიღებს ორ არგუმენტს, პირველი მოთამაშის არჩევანს და მეორე მოთამაშის არჩევანს,
# შემდეგ კი დააბრუნებს რომელმა მოთამაშემ მოიგო


def rock_paper_scissors(choice1, choice2):
    if choice1 == choice2 :
        return 'draw'
    elif choice1 == 'rock' and choice2 == 'scissors' or choice1 == 'scissors' and choice2 == 'paper':
        return 'First player wins!'
    elif choice2 == 'rock' and choice1 == 'scissors' or choice2 == 'scissors' and choice1 == 'paper':
        return 'Second player wins!'
    
choice1 = input('Rock, paper, scissors? ').lower()
choice2 = input('Rock, paper, scissors? ').lower()
print(rock_paper_scissors(choice1, choice2))
    