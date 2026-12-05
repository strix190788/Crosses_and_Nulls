from time import sleep
from turtle import Turtle, done, Screen

size = 150

window = Screen()
window.title("Крестики - нолики")
window.setup(4 * size, 4 * size)

raf = Turtle()
raf.speed(0)

def square():
    raf.up()
    raf.bk(0.5 * size)
    raf.rt(90)
    raf.fd(0.5 * size)
    raf.lt(90)
    raf.down()
    for _ in range(4):
        raf.fd(size)
        raf.lt(90)
    raf.up()

square()
raf.home()
done()