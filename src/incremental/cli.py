import pyxel

pyxel.init(160, 120, "Incremental", 60) # setup window

pyxel.load("test.pyxres")

Cookie_x = 70
Cookie_y = 50

Cursor_x = 80
Cursor_y = 60

Cursor_click=0

def update():
    global Cursor_x, Cursor_y, Cursor_click
    
    if pyxel.btn(pyxel.KEY_RIGHT):
        Cursor_x += 2
    if pyxel.btn(pyxel.KEY_LEFT):
        Cursor_x -= 2
    if pyxel.btn(pyxel.KEY_UP):
        Cursor_y -= 2
    if pyxel.btn(pyxel.KEY_DOWN):
        Cursor_y += 2

    if pyxel.btn(pyxel.KEY_C):
        Cursor_click = 1
        print(Cursor_click)
    else:
        Cursor_click = 0
        print(Cursor_click)

def draw():
    pyxel.cls(0)
    # pyxel.blt(x, y, img, u, v, w, h, [transparent color])
    pyxel.blt(Cookie_x, Cookie_y, 0, 0, 0, 16, 16, 0)
    if Cursor_click == 1:
        pyxel.blt(Cursor_x, Cursor_y, 0, 48, 0, 16, 16, 0)
    else:
        pyxel.blt(Cursor_x, Cursor_y, 0, 32, 0, 16, 16, 0)

    


def main():
    pyxel.run(update, draw)

if __name__ == "__main__":
    main()