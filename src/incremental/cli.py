import pyxel

pyxel.init(160, 120, "Incremental", 60) # setup window

pyxel.load("test.pyxres")

Cookie_x = 24
Cookie_y = 44

Cursor_x = 80
Cursor_y = 60

milk_state = 0

clicked = False

FrameCount = 1

Cursor_click=0
Cursor_last=0 #the number of frame the cursor stay in the clicked position (only graphic)
Cookie_nb=0

On_cookie=0

def update():
    global Cursor_x, Cursor_y, Cursor_click, clicked, Cursor_last, On_cookie, Cookie_nb, FrameCount, milk_state

    FrameCount += 1

    if FrameCount > 60:
        FrameCount = 1
    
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

    if Cursor_x+6 > 24 and Cursor_x+6 < 56 and Cursor_y > 44 and Cursor_y < 76:
        On_cookie = 1
    else:
        On_cookie = 0

    if On_cookie == 1 and Cursor_click == 1 :
        Cookie_nb+=1

    if FrameCount %15 == 1:
        milk_state += 1
        if milk_state >7:
            milk_state = 0
        print(milk_state)

    #print(Cookie_nb)
    #print((Cursor_x,Cursor_y))
    #print(FrameCount)
    
    

def draw():
    pyxel.cls(0)
    # pyxel.blt(x, y, img, u, v, w, h, [transparent color])
    
    if On_cookie == 1 and Cursor_last > 0 :
        pyxel.blt(Cookie_x, Cookie_y, 0, 32, 16, 32, 32, 0)
    else:
        pyxel.blt(Cookie_x, Cookie_y, 0, 0, 16, 32, 32, 0)
    if Cursor_click == 1 or Cursor_last > 0:
        pyxel.blt(Cursor_x, Cursor_y, 0, 48, 0, 16, 16, 0)
        
    else:
        pyxel.blt(Cursor_x, Cursor_y, 0, 32, 0, 16, 16, 0)


    pyxel.blt(100, 100, 0, milk_state*16, 48, 16, 16, 0)

    pyxel.line(24,0,24,120,1)
    pyxel.line(0,44,160,44,1)
    pyxel.line(56,0,56,120,1)
    pyxel.line(0,76,160,76,1)

    if On_cookie == 1:
        pyxel.line(Cursor_x+6,0,Cursor_x+6,120,11)
        pyxel.line(0,Cursor_y,160,Cursor_y,11)
    else:
        pyxel.line(Cursor_x+6,0,Cursor_x+6,120,2)
        pyxel.line(0,Cursor_y,160,Cursor_y,2)

    

    


def main():
    pyxel.run(update, draw)

if __name__ == "__main__":
    main()