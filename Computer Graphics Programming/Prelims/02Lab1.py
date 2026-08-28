import turtle

t = turtle.Turtle()
t.color("#777", "#fff")

def move_right():
    t.penup()
    t.setheading(0)
    t.fd(100)

def move_up():
    t.penup()
    t.setheading(90)
    t.fd(100)

def move_left():
    t.penup()
    t.setheading(180)
    t.fd(100)

def move_down():
    t.penup()
    t.setheading(270)
    t.fd(100)

def draw_square():
    t.pendown()
    t.begin_fill()
    for i in range(4):
        t.forward(50)
        t.left(90)
    t.end_fill()
    t.penup()

def draw_circle():
    t.pendown()
    t.begin_fill()
    t.circle(30)
    t.end_fill()
    t.penup()

def draw_star():
    t.begin_fill()
    t.setheading(36)
    t.pendown()
    for i in range(5):
        t.fd(30)
        t.lt(144)
        t.fd(30)
        t.rt(72)
    t.end_fill()

def color_red():
    t.color("#f00", "#f22")

def color_green():
    t.color("#0b4008", "#4cbb17")

def color_blue():
    t.color("#00f", "#22f")

def color_yellow():
    t.color("orange", "yellow")

def color_white():
    t.color("#777", "#fff")

s = turtle.Screen()
s.listen()
s.bgcolor("#000")

s.onkey(move_up, "Up")
s.onkey(move_down, "Down")
s.onkey(move_left, "Left")
s.onkey(move_right, "Right")

s.onkey(draw_square, "s")
s.onkey(draw_circle, "c")

s.onkey(color_red, "r")
s.onkey(color_green, "g")
s.onkey(color_blue, "b")
s.onkey(color_yellow, "y")
s.onkey(color_white, "w")

s.onkey(draw_star, "*")

s.exitonclick()
