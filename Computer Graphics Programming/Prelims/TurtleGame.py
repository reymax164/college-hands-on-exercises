import turtle

t = turtle.Turtle()
s = turtle.Screen()
s.title("Tic Tac Toe")

def draw_board():
    t.home()

    t.penup()
    t.setheading(225)
    t.fd(424.26)
    t.setheading(0)
    t.fd(200)

    t.pendown()
    t.setheading(90)
    t.fd(600)
    t.penup()
    t.setheading(0)
    t.fd(200)

    t.setheading(270)
    t.pendown()
    t.fd(600)
    t.penup()

    t.setheading(45)
    t.fd(282.84)
    t.setheading(180)
    t.pendown()
    t.fd(600)
    t.penup()

    t.setheading(90)
    t.fd(200)
    t.setheading(0)
    t.pendown()
    t.fd(600)
    t.penup()

    t.goto(-300, -300)
    t.pendown()
    for i in range(4):
        t.fd(600)
        t.lt(90)

    t.penup()
    t.home()

def launch_controls():
    def move_right():
        t.color("#000")
        t.penup()
        t.setheading(0)
        t.fd(100)

    def move_up():
        t.color("#000")
        t.penup()
        t.setheading(90)
        t.fd(100)

    def move_left():
        t.color("#000")
        t.penup()
        t.setheading(180)
        t.fd(100)

    def move_down():
        t.color("#000")
        t.penup()
        t.setheading(270)
        t.fd(100)

    def draw_cross():
        # Move to starting point (bottom-left)
        t.penup()
        t.setheading(225)
        t.fd(141.42)
        t.pencolor("#0000FF")

        t.setheading(45)
        t.pendown()
        t.fd(282.84)
        t.penup()

        t.setheading(180)
        t.fd(200)

        t.setheading(-45)
        t.pendown()
        t.fd(282.84)
        t.penup()

        t.setheading(135)
        t.fd(141.42)
        t.setheading(0)

    def draw_circle():
        t.setheading(270)
        t.fd(100)
        t.color("#f00")

        t.setheading(0)
        t.pendown()
        t.circle(100)
        t.penup()

        t.setheading(90)
        t.fd(100)
        t.setheading(0)

    def win():
        t.pendown()
        t.fd(600)
        t.penup()

    s.listen()
    s.onkey(move_up, "Up")
    s.onkey(move_down, "Down")
    s.onkey(move_left, "Left")
    s.onkey(move_right, "Right")

    s.onkey(draw_circle, "o")
    s.onkey(draw_cross, "x")
    s.onkey(win, "w")

draw_board()
launch_controls()

s.exitonclick()