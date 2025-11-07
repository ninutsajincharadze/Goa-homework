# შექმენი დროში მოგზაურობის ფუნქცია რომელიც მიიღებს სამ არგუმენტს, პირველი იქნება ამჟამინდელი ასაკი, მეორე ამჟამინდელი წელი, 
# ხოლო მესამე იქნება რამდენი ხნით სურს დროში მოგზაურობა,
# ფუნქციამ კი საბოლოოდ უნდა დააბრუნოს რამდენი წლის იქნება მომხმარებელი დროში მოგზაურობის შემდეგ 
# და რომელი წელი იქნება მაშინ


def time_machine(current_age, year, time):
    return("Your age after travelling in time will be " + str(current_age + time) + '. ' + "The year will be " + str(year + time))

current_age = int(input("How old are you? "))
year = int(input("What year is it now? "))
time = int(input("How many years would you like to travel for? "))
print(time_machine(current_age, year, time))