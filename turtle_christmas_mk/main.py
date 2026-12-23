import random
import turtle

# ---------- НАСТРОЙКИ ОТКРЫТКИ ----------
WIDTH = 900
HEIGHT = 700

SKY_COLOR = "#0b1d3a"  # ночное небо - тёмно-синее
GROUND_COLOR = "white"  # снежный покров
TREE_COLOR = "#2e7d32"  # ёлка - зелёная
TRUNK_COLOR = "#795548"  # ствол - коричневый
STAR_COLOR = "#ffd600"  # звезда на макушке - жёлтая
TEXT_COLOR = "#fff8e1"  # цвет надписи - тёплый белый

BAUBLE_COLORS = [
    "#e53935",  # красный
    "#ffd54f",  # жёлтый
    "#42a5f5",  # голубой
    "#ab47bc",  # фиолетовый
]

TREE_X = -150  # где растёт ёлка: центр ствола по горизонтали
TREE_TOP = 120  # высота верхушки ёлки

# ---------- ПОДГОТОВКА ЭКРАНА ----------
screen = turtle.Screen()
screen.setup(WIDTH, HEIGHT)
screen.bgcolor(SKY_COLOR)
screen.title("Новогодняя открытка - Python Turtle")
screen.tracer(0)  # рисуем сами и показываем через screen.update() - так быстрее

t = turtle.Turtle()
t.hideturtle()
t.speed(0)


# ---------- ФУНКЦИИ РИСОВАНИЯ ----------
def draw_rect(x, y, w, h, color):
    """Прямоугольник: (x, y) - левый верхний угол."""
    t.penup()
    t.goto(x, y)
    t.setheading(0)  # смотрим вправо
    t.pendown()
    t.color(color)
    t.begin_fill()
    for _ in range(2):
        t.forward(w)
        t.right(90)
        t.forward(h)
        t.right(90)
    t.end_fill()


def draw_triangle(x, y, width, height, color):
    """Равнобедренный треугольник: (x, y) - вершина, width - основание."""
    t.penup()
    t.goto(x, y)
    t.pendown()
    t.color(color)
    t.begin_fill()
    t.goto(x + width / 2, y - height)  # правый нижний угол
    t.goto(x - width / 2, y - height)  # левый нижний угол
    t.goto(x, y)  # обратно к вершине
    t.end_fill()


def draw_tree(x, top_y):
    """Ёлка из трёх треугольников + ствол. (x, top_y) - верхушка."""
    # ярусы ёлки: (ширина, высота). Каждый следующий - шире и ниже.
    for width, height in [(150, 110), (220, 130), (290, 150)]:
        draw_triangle(x, top_y, width, height, TREE_COLOR)
        top_y -= height * 0.7  # следующий ярус перекрывает предыдущий на треть
    # ствол
    draw_rect(x - 25, top_y, 50, 60, TRUNK_COLOR)
    return top_y + 60  # нижняя точка ёлки - тут будет снег


def draw_baubles(x, top_y):
    """Шарики-украшения: 10 штук со случайными цветами на ярусах ёлки."""
    tiers = [(150, 110), (220, 130), (290, 150)]
    for width, height in tiers:
        for _ in range(3):  # по 3 шарика на каждом ярусе
            bx = x + random.uniform(-width / 2 + 15, width / 2 - 15)
            by = top_y - random.uniform(10, height - 10)
            t.penup()
            t.goto(bx, by)
            t.dot(18, random.choice(BAUBLE_COLORS))
        top_y -= height * 0.7


def draw_star(x, y, size, color):
    """Пятиконечная звезда: рисуется 5 отрезками с поворотом 144 градуса."""
    t.penup()
    t.goto(x - size * 0.55, y - size * 0.25)
    t.setheading(0)
    t.color(color)
    t.pendown()
    t.begin_fill()
    for _ in range(5):
        t.forward(size)
        t.right(144)
    t.end_fill()


def draw_snowflake(x, y, size, color="white"):
    """Снежинка: 6 лучей, на каждом луче по 3 веточки."""
    t.penup()
    t.goto(x, y)
    t.setheading(90)  # первый луч - вверх
    t.color(color)
    t.pendown()
    for _ in range(6):  # 6 лучей: полный круг 360 / 60 градусов
        for _ in range(3):  # луч из трёх отрезков с веточками
            t.forward(size / 3)
            t.backward(size / 6)  # веточка назад
            t.right(45)
            t.forward(size / 6)  # веточка вбок
            t.left(45)
            t.forward(size / 6)
        t.backward(size)  # вернуться в центр снежинки
        t.right(60)  # повернуться к следующему лучу
    t.penup()


def draw_sky_stars():
    """Маленькие звёздочки на ночном небе."""
    for _ in range(40):
        x = random.uniform(-WIDTH / 2 + 10, WIDTH / 2 - 10)
        y = random.uniform(0, HEIGHT / 2 - 10)
        t.penup()
        t.goto(x, y)
        t.dot(random.choice([3, 4, 5]), "#fdf6e3")


# ---------- РИСУЕМ ОТКРЫТКУ ----------
draw_sky_stars()  # звёзды на небе
tree_bottom = draw_tree(TREE_X, TREE_TOP)
draw_baubles(TREE_X, TREE_TOP)
draw_star(TREE_X, TREE_TOP + 40, 45, STAR_COLOR)  # звезда на макушке

# сугроб: белая полоса внизу экрана
draw_rect(-WIDTH / 2, -HEIGHT / 2, WIDTH, 35, GROUND_COLOR)
# ножки ёлки прячутся в сугробе
draw_rect(TREE_X - 90, tree_bottom - 15, 180, 20, GROUND_COLOR)

# пара больших снежинок украсит пустые места открытки
draw_snowflake(280, 180, 70)
draw_snowflake(-330, 120, 55)
draw_snowflake(320, -100, 45)

# надпись: поздравление в правом верхнем углу
t.penup()
t.goto(140, 220)
t.color(TEXT_COLOR)
t.write("С НОВЫМ ГОДОМ!", align="left", font=("Arial", 42, "bold"))
t.goto(140, 160)
t.color("#cfd8dc")
t.write("Пусть все желания сбудутся!", align="left", font=("Arial", 22, "normal"))


# ---------- АНИМАЦИЯ СНЕГОПАДА ----------
def make_snow(count):
    """Создаёт список снежинок: [x, y, скорость, размер]."""
    snow = []
    for _ in range(count):
        snow.append(
            [
                random.uniform(-WIDTH / 2, WIDTH / 2),
                random.uniform(-HEIGHT / 2, HEIGHT / 2),
                random.uniform(2, 6),
                random.choice([3, 4, 5, 6]),
            ]
        )
    return snow


snow_t = turtle.Turtle()  # отдельная черепаха: только для снега
snow_t.hideturtle()
snow_t.penup()
snow_t.speed(0)

snow = make_snow(80)

while True:
    snow_t.clear()
    for flake in snow:
        flake[1] -= flake[2]  # снежинка падает вниз со своей скоростью
        if flake[1] < -HEIGHT / 2:  # долетела до низа - вернём наверх
            flake[1] = HEIGHT / 2
            flake[0] = random.uniform(-WIDTH / 2, WIDTH / 2)
        snow_t.goto(flake[0], flake[1])
        snow_t.dot(flake[3] * 2, "white")
    screen.update()  # показываем готовый кадр
