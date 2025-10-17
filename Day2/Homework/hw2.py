# დავალება sololearn comparison operations ჩათვლით
# w3 operator ჩათვლით


x = 'fun'
y = 'yay'

def myfunc():
    x = 'good'
    global y
    y = 'lol'
    print('python is ' + x)
myfunc()

print(x)
print(y)

import random
print(random.randrange(1,20))

a = "mshia"
print(len(a))

txt = "The best things in life are free!"
print("free" in txt)

n = 'Message'
print(len(n))

last_name = 'Jintcharadze'
first_name = 'NINA'
b = last_name.upper()
k = first_name.lower()

print(b)

m = """Bububu
babbaabbba
blablabla"""

print(m)

v = "me mkvia ninutsa"
print(v[0:9])
print(len(v))

for g in "data science":
    print(g)

for v in "didebashvili":
    print(v)

chemi_texti = "agar minda universitetshi"
print('agar' in chemi_texti)

txt = 'kalkulusi momcons'
print('momcons' in txt)
if "momcons" in txt:
    print("dzalian momcons")
    print("expensive" not in txt)
    print('expensive' in txt)
if 'expensive' not in txt:
    print("mainc momcons")


w = 'pyhton is fun'
print(w[2:5])
print(w[:5])
print(w[2:])
print(w[-5:-2])

skola = "lame"
print(skola.upper())




bb = " Hellloooooooo"
print(bb.strip())
print(bb)
print(bb.replace("H", 'J'))
kk = "hello reader"
ss = " hello world "
print(kk.split(","))
print(ss.strip(","))

k = ss.strip()
print(k)


age = 18
tttxt = f"I am Ninutsa, my age is {age}"
print(tttxt)


clr = 'green'
print(f"I am {age} years old")
print(f"My eyes are {clr}")

price = 65.19
textt = f"the price is {price:.2f}"
print(textt)


print(f"The price is {20*7} dollars")

print("we are \"vikings\" from the north")
print("we are \\vikings from the north")
print("we are \n vikings from the north")
print("we are \t vikings from the north")
print("we are \r vikings")
print("my name is\rNinutsa")
print("his name is\t Gio")
print("his name\b is Gio")
print("my dog is \f old")

nin = 'Ninutsa'
print(nin.capitalize())
print(nin.upper())
print(nin.lower())
print(nin.casefold())
print(nin.casefold)


for j in "Jintcharadze":
    print(j)

print(nin.encode())
print(nin.endswith(a))

#def myfunc():
# doo = "HHELLLOOOOO"
#   print(doo.casefold())
#   print(doo.center(10, "-"))
#   print(doo.count("o"))
#   text = "hello"
#   print(text.encode())
#   print(text.endswith('o'))
#   txt = "H\te\tl\tl\tl\to"
#   print(txt.expandtabs(4))
#   sent = 'Crash is the best movie ever'
#   print(sent.find("movie"))
#   l = input("what's your name? ")
#   n = input("how old are you? ")
#   new_txt = "Your name is {} and you are {} years old."
#   print(new_txt.format(l, n))

# myfunc()


info = {"name": "John", "age": 30}
text2 = "My name is {name} and I am {age} years old."
print(text2.format_map(info))

print(text2.index("n"))

text3 = "Python3"
print(text3.isalnum())
print(text3.isalpha())
print(text3.isdecimal())
print(text3.isdigit())
print(text3.isprintable())


def myfunc():
  num1 = 5
  num2 = 7

if b > a:
    print("b is more than a")
else:
    print("b is not more than a")

myfunc()


print(bool("hello"))
print(bool(16))

print(bool(["apple", "cherry", "banana"]))
print(bool(False))


class myclass():
    def __len__(self):
        return 0 
    
myobj = myclass()
print(bool(myobj))

def myFunction():
    return False

print(myFunction())

def myFunction() :
    return False

if myFunction():
    print("yes")
else:
   print("no")



o = 180
print(isinstance(x, int))

