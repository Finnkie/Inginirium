import turtle
from sky import sky

t = turtle.Pen()

sky(t)

# Ствол ёлки
t.penup()
t.goto(300, -510)  # верхний левый угол
t.pendown()
t.color("brown", "brown")  # контур и заливка — синие
t.begin_fill()
t.goto(360, -510)  # верхний правый
t.goto(360, -630)  # нижний правый
t.goto(300, -630)  # нижний левый
t.goto(300, -510)  # замкнуть (верхний левый угол)
t.end_fill()

# Крона ёлки
t.color("green", "green")  # контур и заливка — синие
t.begin_fill()
t.forward(260)

t.left(135)
t.forward(130)
t.right(135)
t.forward(92)  # 0,707 * 130

t.left(135)
t.forward(130)
t.right(135)
t.forward(92)

t.left(135)
t.forward(130)
t.right(135)
t.forward(92)

t.left(135)
t.forward(325)

t.left(90)
t.forward(325)

t.left(135)
t.forward(92)
t.right(135)
t.forward(130)  # 0,707 * 130
t.left(135)

t.forward(92)
t.right(135)
t.forward(130)
t.left(135)

t.forward(92)
t.right(135)
t.forward(130)  # 0,707 * 130
t.left(135)
t.forward(260)

t.end_fill()

turtle.done()
