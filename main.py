from time import sleep
from turtle import Turtle, done, Screen, listen, onscreenclick
smb_wins = False
cross_turn = True
steps = 0
size = 150
u_line = ([-size, size], [0, size], [size, size])
c_line = ([-size, 0], [0, 0], [size, 0])
d_line = ([-size, -size], [0, -size], [size, -size])
centers = (u_line, c_line, d_line)

rezults = [[0,0,0],
           [0,0,0],
           [0,0,0]]

window = Screen()
window.title("Крестики - нолики")
window.setup(4 * size, 4 * size)

raf = Turtle()
raf.speed(0)


def cross(koord):
    raf.up()
    raf.goto(koord[0] - 0.4 * size,koord[1] + 0.4 * size)
    raf.down()
    raf.goto(koord[0] + 0.4 * size,koord[1] - 0.4 * size)
    raf.up()
    raf.goto(koord[0] - 0.4 * size,koord[1] - 0.4 * size)
    raf.down()
    raf.goto(koord[0] + 0.4 * size,koord[1] + 0.4 * size)


def null(koord):
    raf.up()
    raf.goto(koord[0], koord[1] - 0.4 * size)
    raf.down()
    raf.circle(0.4 * size)
    

def square(koord):
    raf.up()
    raf.goto(koord[0],koord[1])
    raf.bk(0.5 * size)
    raf.rt(90)
    raf.fd(0.5 * size)
    raf.lt(90)
    raf.down()
    for _ in range(4):
        raf.fd(size)
        raf.lt(90)
    raf.up()
    
    
def draw_deck():
    for line in centers:
        for cnt in line:
            square(cnt)

def what_square(x,y):
    if abs(y) > 1.5 * size or abs(x) > 1.5 * size:
        pass
    else:
        if y > 0.5 * size:
            stroka = 0
        elif y < -0.5 * size:
            stroka = 2
        else:
            stroka = 1
            
        if x > 0.5 * size:
            stolbec = 2
        elif x < -0.5 * size:
            stolbec = 0
        else:
            stolbec = 1
            
        return stroka, stolbec


def check_win():
    wins = ((rezults[0][0], rezults[0][1], rezults[0][2]),
            (rezults[1][0], rezults[1][1], rezults[1][2]),
            (rezults[2][0], rezults[2][1], rezults[2][2]),            
            (rezults[0][0], rezults[1][0], rezults[2][0]),
            (rezults[0][1], rezults[1][1], rezults[2][1]),
            (rezults[0][2], rezults[1][2], rezults[1][2]),           
            (rezults[0][0], rezults[1][1], rezults[2][2]),
            (rezults[2][0], rezults[1][1], rezults[0][2]),
            )
    for a, b, c in wins:
        if a == b == c and a != 0:
            return True
    return False
    

def left_click(x, y):
    global cross_turn, steps, smb_wins
    if steps < 9 and smb_wins == False:       
        stroka, stolbec = what_square(x, y)
        if rezults[stroka][stolbec] == 0:
            steps += 1
            coords = centers[stroka][stolbec] 
            if cross_turn:
                cross(coords)
                rezults[stroka][stolbec] = 1
            else:
                null(coords)
                rezults[stroka][stolbec] = -1
            
            if check_win():
                smb_wins = True
                if cross_turn:
                    print("Крест победил")
                else:
                    print("Нолик уделал крестик")
            
            cross_turn = not cross_turn
            
# -----------------------START----------------
draw_deck()


window.update()
listen()
onscreenclick(left_click, 1)
done()