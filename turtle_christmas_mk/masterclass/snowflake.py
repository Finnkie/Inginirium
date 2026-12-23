# import turtle

# t = turtle.Pen()
# t.speed(0)


def branch(t):
    t.pensize(3)
    t.forward(50)
    t.right(50)
    t.forward(20)
    t.backward(20)
    t.left(100)
    t.forward(20)
    t.backward(20)
    t.right(50)


def flake(t):
    branch(t)
    branch(t)
    branch(t)
    t.forward(20)
    t.backward(170)


def snowflake(t):
    t.left(30)
    flake(t)
    t.left(60)
    flake(t)
    t.left(60)
    flake(t)
    t.left(60)
    flake(t)
    t.left(60)
    flake(t)
    t.left(60)
    flake(t)
