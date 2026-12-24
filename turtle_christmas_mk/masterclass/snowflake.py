# import turtle

# t = turtle.Pen()
# t.speed(0)
SCALE = 0.5


def branch(t):
    t.pensize(3)
    t.forward(SCALE * 50)
    t.right(50)
    t.forward(SCALE * 20)
    t.backward(SCALE * 20)
    t.left(100)
    t.forward(SCALE * 20)
    t.backward(SCALE * 20)
    t.right(50)


def flake(t):
    branch(t)
    branch(t)
    branch(t)
    t.forward(SCALE * 20)
    t.backward(SCALE * 170)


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
