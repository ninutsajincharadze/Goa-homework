# 4) შექმენი ფუნქცია რომელიც მიიღებს ორ არგუმენტს, პირველი იქნება სია,
#  მეორე კი ელემენტი, ფუნქციამ უნდა დააბრუნოს არსებობს თუარა სიაში ის ელემენტი რომელიც მეორე არგუმენტად გადაეცა


           

def num_in_list(mylist, element):
    for i in range(len(mylist)) :
        if mylist[i] == element :
            return "included"
        
print(num_in_list([2, 'apple', 13, 5], 'apple'))