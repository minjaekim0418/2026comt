import turtle
t = turtle.Turtle()
t.shape("turtle")
t.speed(50)

def triangle(color):
    t.fillcolor(color)
    t.begin_fill()
    t.forward(100)
    t.left(120)
    t.forward(100)
    t.left(120)
    t.forward(100)
    t.left(120)
    t.end_fill()
    
def rectangle(color):
    t.fillcolor(color)
    t.begin_fill()
    t.forward(100)
    t.left(90)
    t.forward(100)
    t.left(90)
    t.forward(100)
    t.left(90)
    t.end_fill()
    
def treepart1(color):
    t.penup()
    t.fillcolor(color)
    t.begin_fill()
    triangle(color)
    t.end_fill()

def treepart2(color):
    t.forward(33)
    t.fillcolor(color)
    t.begin_fill()
    t.right(90)
    t.forward(90)
    t.left(90)
    t.forward(34)
    t.left(90)
    t.forward(90)
    t.left(90)
    t.forward(34)
    t.end_fill()

def tree(color):
    treepart1(color)
    t.right(90)
    t.forward(55)
    t.left(90)
    treepart1(color)
    treepart2('brown')
    
def home(roof,bottom):
    triangle(roof)
    t.right(90)
    rectangle(bottom)

    

tree('green')
t.penup()
t.forward(200)
t.right(180)
tree('green')
t.penup()
t.forward(200)
t.right(180)
tree('green')
t.forward(200)
t.right(180)
home("blue","yellow")

t.left(90)
t.forward(300)
