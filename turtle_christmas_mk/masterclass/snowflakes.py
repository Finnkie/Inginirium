import turtle
import snowflake
import random

# t = turtle.Pen()

window_width = 640
window_height = 480


def random_snowflake(t):
    x = random.randint(0 - window_width, window_width)
    y = random.randint(0, window_height)
    t.penup()
    t.goto(x, y)
    t.pendown()
    t.speed(0)
    snowflake.snowflake(t)


# random_snowflake()
# random_snowflake()
# random_snowflake()
# random_snowflake()
# random_snowflake()


# turtle.done()
