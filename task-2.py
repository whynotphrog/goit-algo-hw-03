import turtle


def koch_curve(t, order, size):
    if order == 0:
        t.forward(size)
    else:
        size /= 3
        koch_curve(t, order - 1, size)
        t.left(60)
        koch_curve(t, order - 1, size)
        t.right(120)
        koch_curve(t, order - 1, size)
        t.left(60)
        koch_curve(t, order - 1, size)


def draw_snowflake(order, size=300):
    t = turtle.Turtle()
    screen = turtle.Screen()
    t.speed(0)

    for _ in range(3):
        koch_curve(t, order, size)
        t.right(120)

    screen.mainloop()


if __name__ == "__main__":
    level = int(input("Enter recursion level: "))
    draw_snowflake(level)