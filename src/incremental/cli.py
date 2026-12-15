import pyxel

pyxel.init(160, 120) # setup window

pyxel.load("test.pyxres") # load 1st sprite

sprite1 = pyxel.Image(16, 16) # save bank 0 sprite to a custom Image Object
sprite1.blt(0, 0, 0, 0, 0, 16, 16)

sprite3 = pyxel.Image(16, 16)
sprite3.blt(0, 0, 0, 16, 0, 16, 16)

pyxel.load("test2.pyxres")

sprite2 = pyxel.Image(16, 16)
sprite2.blt(0, 0, 0, 0, 0, 16, 16)

sprite1_x = 70
sprite1_y = 50

pyxel.cls(0) # clear screen

def update():
    global sprite1_x, sprite1_y
    
    if pyxel.btn(pyxel.KEY_RIGHT):
        sprite1_x += 2
    if pyxel.btn(pyxel.KEY_LEFT):
        sprite1_x -= 2
    if pyxel.btn(pyxel.KEY_UP):
        sprite1_y -= 2
    if pyxel.btn(pyxel.KEY_DOWN):
        sprite1_y += 2

def draw():
    # pyxel.blt(x, y, img, u, v, w, h, [colkey])
    pyxel.blt(sprite1_x, sprite1_y, sprite1, 0, 0, 16, 16, 0)
    pyxel.blt(0, 0, sprite2, 0, 0, 16, 16, 0)
    pyxel.blt(30, 50, sprite3, 0, 0, 16, 16, 0)


def main():
    pyxel.run(update, draw)

if __name__ == "__main__":
    main()