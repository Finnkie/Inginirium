import turtle
from snowflakes import random_snowflake

t = turtle.Pen()

# Нарисовать синий прямоугольник, покрывающий верхнюю половину
t.penup()
t.goto(-980, 810)  # верхний левый угол
t.pendown()
t.color("blue", "blue")  # контур и заливка — синие
t.begin_fill()
t.goto(980, 810)  # верхний правый
t.goto(980, 0)  # нижний правый (середина экрана)
t.goto(-980, 0)  # нижний левый (середина экрана)
t.goto(-980, 810)  # замкнуть
t.end_fill()

t.pencolor("white")
random_snowflake(t)
random_snowflake(t)
random_snowflake(t)
random_snowflake(t)
random_snowflake(t)


turtle.done()
