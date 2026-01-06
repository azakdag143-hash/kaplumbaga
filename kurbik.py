import turtle
ekran=turtle.Screen()
ekran.bgcolor("red")
kalem=turtle.Turtle()
kalem.color("white")
kalem.speed(10)
kalem.up()
kalem.goto(-100,200)
kalem.down()
kalem.pensize(3)
kalem.begin_fill()

for i in range(5):
    kalem.forward(100)
    kalem.right(144)
kalem.up()
kalem.goto(-50,175)
kalem.down()
kalem.circle(10)
kalem.end_fill()
kalem.up()
kalem.goto(-230,100)
kalem.down()
kalem.begin_fill()
kalem.circle(100)
kalem.end_fill()
kalem.up()
kalem.goto(-180,130)
kalem.color("red")
kalem.begin_fill()
kalem.circle(70)
kalem.end_fill()

"""
for k in range(8):
    for i in range(8):
        kalem.forward(50)
        kalem.right(45)
    kalem.right(45)
for i in range(4):
    kalem.circle(50)
    kalem.right(90)
"""

turtle.done()