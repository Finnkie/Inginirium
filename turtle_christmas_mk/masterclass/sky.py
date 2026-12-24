import turtle
from snowflakes import random_snowflake

# t = turtle.Pen()


def sky(t):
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

    # Солнце в правом верхнем углу
    t.penup()
    t.goto(820, 520)  # точка на окружности (центр будет правее на 40)
    t.setheading(0)  # смотрим вправо, чтобы центр был справа от точки
    t.pendown()
    t.color("yellow", "yellow")
    t.begin_fill()
    t.circle(100)
    t.end_fill()


# turtle.done()
