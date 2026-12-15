import pyxel

pyxel.init(160, 120, "Incremental", 60) # setup window

pyxel.load("test.pyxres")

Cookie_x = 32
Cookie_y = 52

Cursor_x = 80
Cursor_y = 60

clicked = False

Cursor_click=0
Cursor_last=0 #the number of frame the cursor stay in the clicked position (only graphic)
Cookie_nb=0

def update():
    global Cursor_x, Cursor_y, Cursor_click, clicked, Cursor_last
    
    if pyxel.btn(pyxel.KEY_RIGHT):
        Cursor_x += 2
        if Cursor_x > 144:
            Cursor_x =144
    if pyxel.btn(pyxel.KEY_LEFT):
        Cursor_x -= 2
        if Cursor_x < 1:
            Cursor_x =1
    if pyxel.btn(pyxel.KEY_UP):
        Cursor_y -= 2
        if Cursor_y < 1:
            Cursor_y =1
    if pyxel.btn(pyxel.KEY_DOWN):
        Cursor_y += 2
        if Cursor_y > 104:
            Cursor_y =104


    if pyxel.btnp(pyxel.KEY_C):
        Cursor_click = 1
        Cursor_last = 6
    else:
        Cursor_click = 0

    Cursor_last -=1

    if Cursor_last < -10:
        Cursor_last = -10

    if Cursor_x > 32 and Cursor_x < 48 and Cursor_y > 52 and Cursor_y < 68:
        print('TEST')
    print((Cursor_x,Cursor_y))
    
    

def draw():
    pyxel.cls(0)
    # pyxel.blt(x, y, img, u, v, w, h, [transparent color])
    pyxel.blt(Cookie_x, Cookie_y, 0, 0, 0, 16, 16, 0)
    if Cursor_click == 1 or Cursor_last > 0:
        pyxel.blt(Cursor_x, Cursor_y, 0, 48, 0, 16, 16, 0)
        
    else:
        pyxel.blt(Cursor_x, Cursor_y, 0, 32, 0, 16, 16, 0)

    pyxel.line(32,0,32,120,1)
    pyxel.line(0,52,160,52,1)
    pyxel.line(48,0,48,120,1)
    pyxel.line(0,68,160,68,1)

    pyxel.line(Cursor_x,0,Cursor_x,120,2)
    pyxel.line(0,Cursor_y,160,Cursor_y,2)

    


def main():
    pyxel.run(update, draw)

if __name__ == "__main__":
    main()