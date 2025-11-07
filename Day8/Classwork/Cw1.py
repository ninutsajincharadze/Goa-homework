
from turtle import *

def drawing_triangle() :
    forward(100)
    left(135)
    forward(100)
    left(113)
    forward(100)

for i in range(100):
    drawing_triangle()

speed(100)
exitonclick()