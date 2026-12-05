from time import sleep
from turtle import Turtle, done, Screen
window = Screen()
window.title("Крестики - нолики")
window.setup(500, 500)

raf = Turtle()
raf.speed(0)

def square():
    raf.up()
    raf.bk(50)
    raf.rt(90)
    raf.fd(50)
    raf.lt(90)
    raf.down()
    for _ in range(4):
        raf.fd(100)
        raf.lt(90)
    raf.up()

square()
raf.home()
done()