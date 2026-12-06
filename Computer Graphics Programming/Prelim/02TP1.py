"""
Reyes, John Maxine P.
BSIT 401

Computer Graphics Programming
02 Task Performance 1

Tic-tac-toe

Click the number of box you wan to fill in
1  2  3
4  5  6
7  8  9

First turn is "X"
Second turn is "O"
and so on.

The player that got 3 in a horizontal, vertical, or diagonal line wins.

Press 'r' to restart

There is no win detection, play fairly.
"""


import turtle

t = turtle.Turtle()
s = turtle.Screen()
s.title("Tic-tac-toe Game")

def draw_board():
    t.speed(10)
    t.home()

    t.penup()
    t.pensize(3)
    t.goto(-100, -300)
    t.setheading(0)

    t.pendown()
    t.goto(-100, 300)
    t.penup()
    t.goto(100, 300)

    t.pendown()
    t.goto(100, -300)
    t.penup()

    t.goto(300, -100)
    t.pendown()
    t.goto(-300, -100)
    t.penup()

    t.goto(-300, 100)
    t.pendown()
    t.goto(300, 100)
    t.penup()

    t.goto(-300, -300)
    t.pendown()
    for i in range(4):
        t.fd(600)
        t.lt(90)

    t.penup()
    t.home()

def draw_cross():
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
    t.color("#000")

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
    t.color("#000")

current_player = "x"
def turn_switcher():
    global current_player
    if current_player == "x":
        draw_cross()
        current_player = "o"
    else:
        draw_circle()
        current_player = "x"

def controls():
    remaining_turns = [1, 2, 3, 4, 5, 6, 7, 8, 9]

    def box_1():
        if 1 in remaining_turns:
            t.goto(-200, 200)
            turn_switcher()
            remaining_turns.remove(1)

    def box_2():
        if 2 in remaining_turns:
            t.goto(0, 200)
            turn_switcher()
            remaining_turns.remove(2)

    def box_3():
        if 3 in remaining_turns:
            t.goto(200, 200)
            turn_switcher()
            remaining_turns.remove(3)

    def box_4():
        if 4 in remaining_turns:
            t.goto(-200, 0)
            turn_switcher()
            remaining_turns.remove(4)

    def box_5():
        if 5 in remaining_turns:
            t.goto(0, 0)
            turn_switcher()
            remaining_turns.remove(5)

    def box_6():
        if 6 in remaining_turns:
            t.goto(200, 0)
            turn_switcher()
            remaining_turns.remove(6)

    def box_7():
        if 7 in remaining_turns:
            t.goto(-200, -200)
            turn_switcher()
            remaining_turns.remove(7)

    def box_8():
        if 8 in remaining_turns:
            t.goto(0, -200)
            turn_switcher()
            remaining_turns.remove(8)

    def box_9():
        if 9 in remaining_turns:
            t.goto(200, -200)
            turn_switcher()
            remaining_turns.remove(9)

    s.listen()

    s.onkey(box_1, "1")
    s.onkey(box_2, "2")
    s.onkey(box_3, "3")
    s.onkey(box_4, "4")
    s.onkey(box_5, "5")
    s.onkey(box_6, "6")
    s.onkey(box_7, "7")
    s.onkey(box_8, "8")
    s.onkey(box_9, "9")

    def restart():
        global current_player
        current_player = "x"

        t.clear()
        draw_board()
        controls()
    s.onkey(restart, "r")

draw_board()
controls()

s.exitonclick()