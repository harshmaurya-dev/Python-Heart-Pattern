import turtle
import math

screen = turtle.Screen()
screen.bgcolor("black")
screen.title("Python Heart Pattern")
screen.setup(width=900, height=700)

heart = turtle.Turtle()
heart.speed(0)
heart.color("red")
heart.pensize(3)

heart.penup()
heart.goto(0, -100)
heart.pendown()

heart.begin_fill()

for angle in range(360):
    x = 16 * (math.sin(math.radians(angle)) ** 3)
    y = (13 * math.cos(math.radians(angle))
         - 5 * math.cos(math.radians(2*angle))
         - 2 * math.cos(math.radians(3*angle))
         - math.cos(math.radians(4*angle)))

    heart.goto(x*15, y*15)

heart.end_fill()

heart.hideturtle()

turtle.done()