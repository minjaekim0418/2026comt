import turtle
t = turtle.Turtle()
t.speed(10)

def move(x, y):
    t.penup()
    t.goto(x, y)
    t.pendown()

def square(width, height, color):
    t.fillcolor(color)
    t.begin_fill()
    t.forward(width)
    t.left(90)
    t.forward(height)
    t.left(90)
    t.forward(width)
    t.left(90)
    t.forward(height)
    t.left(90)
    t.end_fill()

def triangle(size, color):
    t.fillcolor(color)
    t.begin_fill()
    t.forward(size)
    t.left(120)
    t.forward(size)
    t.left(120)
    t.forward(size)
    t.left(120)
    t.end_fill()

def drawCircle(size, color):
    t.fillcolor(color)
    t.begin_fill()
    t.circle(size)
    t.end_fill()

def tree(x):
    move(x, 0)
    square(20, 50, "brown")
    move(x + 10, 45)
    drawCircle(30, "green")

def house(x, wall, roof):
    move(x, 0)
    square(100, 100, wall)
    move(x, 100)
    triangle(100, roof)
    move(x + 15, 0)
    square(30, 50, "brown")
    move(x + 60, 50)
    square(25, 25, "white")

def cloud(x):
    t.pencolor("white")
    move(x, 205)
    drawCircle(20, "white")
    move(x + 25, 205)
    drawCircle(28, "white")
    move(x + 50, 205)
    drawCircle(20, "white")
    t.pencolor("black")

move(-320, 0)
square(640, 280, "lightblue")
move(-320, -150)
square(640, 150, "lightgreen")

move(-320, -110)
square(640, 70, "gray")
move(-280, -78)
square(60, 6, "yellow")
move(-140, -78)
square(60, 6, "yellow")
move(80, -78)
square(60, 6, "yellow")
move(220, -78)
square(60, 6, "yellow")

move(270, 200)
drawCircle(30, "yellow")

cloud(-190)
cloud(25)

move(-290, 0)
square(70, 150, "purple")
move(-280, 110)
square(20, 20, "yellow")
move(-250, 110)
square(20, 20, "yellow")
move(-280, 70)
square(20, 20, "yellow")
move(-250, 70)
square(20, 20, "yellow")
move(-280, 30)
square(20, 20, "yellow")
move(-250, 30)
square(20, 20, "yellow")

tree(-180)
tree(40)
tree(260)


house(-110, "pink", "red")
house(110, "orange", "blue")


move(-60, -85)
square(100, 25, "red")
move(-35, -60)
square(50, 18, "white")
move(-35, -95)
drawCircle(10, "black")
move(15, -95)
drawCircle(10, "black")

move(-250, -138)
drawCircle(6, "red")
move(-120, -138)
drawCircle(6, "yellow")
move(110, -138)
drawCircle(6, "red")
move(240, -138)
drawCircle(6, "yellow")
