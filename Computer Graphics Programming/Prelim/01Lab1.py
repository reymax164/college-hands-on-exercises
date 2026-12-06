import turtle

screen = turtle.Screen()
t = turtle.Turtle()

screen.listen()
t.penup()

def draw():
    # move down
    t.rt(90)
    t.fd(80)

    # move left
    t.rt(90)
    t.fd(80)
    t.rt(180)

    # draw green square
    t.pendown()
    t.color("black", "green")
    t.begin_fill()
    t.fd(160)
    t.lt(90)
    t.fd(160)
    t.lt(90)
    t.fd(160)
    t.lt(90)
    t.fd(160)
    t.end_fill()
    t.penup()

    t.color("black")
    t.begin_fill()
    t.lt(90)
    t.fd(40)
    t.lt(90)

    t.pendown()

    # mouth start
    t.fd(60)
    t.rt(90)
    t.fd(20)
    t.lt(90)
    t.fd(60)

    # right eye
    t.lt(90)
    t.fd(40)
    t.lt(90)
    t.fd(40)
    t.lt(90)
    t.fd(120)

    # left eye
    t.lt(90)
    t.fd(40)
    t.lt(90)
    t.fd(40)
    t.lt(90)
    t.fd(60)

    # mouth continue
    t.lt(90)
    t.fd(20)
    t.rt(90)
    t.fd(60)

    t.rt(90)
    t.fd(20)
    t.rt(90)
    t.fd(20)
    t.lt(90)
    t.fd(40)
    t.lt(90)
    t.fd(20)
    t.rt(90)
    t.fd(20)
    t.end_fill()
    t.penup()

    # move up
    t.fd(115)
    t.rt(90)
    t.fd(180)

    # R
    t.color("red")
    t.pendown()
    t.fd(90)
    t.rt(90)
    t.fd(45)
    t.rt(90)
    t.fd(45)
    t.rt(90)
    t.fd(45)
    t.lt(135)
    t.fd(64)
    t.penup()

    # move right
    t.lt(45)
    t.fd(20)
    t.lt(90)

    # E stem and top
    t.pendown()
    t.fd(90)
    t.rt(90)
    t.fd(45)
    t.penup()

    # E middle
    t.lt(180)
    t.fd(45)
    t.lt(90)
    t.fd(45)
    t.lt(90)
    t.pendown()
    t.fd(45)
    t.penup()

    # E bottom
    t.lt(180)
    t.fd(45)
    t.lt(90)
    t.fd(45)
    t.lt(90)
    t.pendown()
    t.fd(45)
    t.penup()

    # move top-right
    t.fd(65)
    t.lt(90)
    t.fd(90)
    t.lt(180)

    # Y top
    t.pendown()
    t.fd(45)
    t.rt(90)
    t.fd(45)
    t.rt(90)
    t.fd(45)

    t.penup()
    t.rt(180)
    t.fd(45)
    t.lt(90)
    t.fd(22.5)
    t.rt(90)

    # Y bottom
    t.pendown()
    t.fd(45)
    t.penup()

    # move right
    t.lt(90)
    t.fd(42.5)
    t.lt(90)

    # E stem and top
    t.pendown()
    t.fd(90)
    t.rt(90)
    t.fd(45)
    t.penup()

    # E middle
    t.lt(180)
    t.fd(45)
    t.lt(90)
    t.fd(45)
    t.lt(90)
    t.pendown()
    t.fd(45)
    t.penup()

    # E bottom
    t.lt(180)
    t.fd(45)
    t.lt(90)
    t.fd(45)
    t.lt(90)
    t.pendown()
    t.fd(45)
    t.penup()

    # S
    t.fd(20)
    t.pendown()
    t.fd(45)
    t.lt(90)
    t.fd(45)
    t.lt(90)
    t.fd(45)
    t.rt(90)
    t.fd(45)
    t.rt(90)
    t.fd(45)

screen.onkey(draw, "space")
screen.exitonclick()