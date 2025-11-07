# შევქმნათ ფუნქცია რომელსაც გადაეცემა რიცხვი არგუმენტად და დაგვიბრუნებს ეს რიცხვი დადებითია თუ უარყოფითი

def even_or_odd(number):
    if number > 0 :
        return "positive"
    else:
        return 'negative'
    
print(even_or_odd(4))