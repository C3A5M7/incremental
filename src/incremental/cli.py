import pyxel

pyxel.init(160, 120, "Incremental", 60) # setup window

pyxel.load("Sprite.pyxres")

Cookie_x = 16
Cookie_y = 44

Cursor_x = 80
Cursor_y = 60

milk_state = 0
milk_Level = 120 #-1y per 1000 cookies max at 16000 cookies (the level is not lowered if you get less cookies after)

clicked = False

FrameCount = 1

Cursor_click=0
Cursor_last=0 #the number of frame the cursor stay in the clicked position (only graphic)
Cookie_nb=0
CookiePerSecond=0

On_cookie=0

Mouse_mode=0

exposant=False
exposant_nb=0
exposant_temp=0


#Building
Clicker=0
Grandma=0
Farm=0
Mine=0
Factory=0
Bank=0
Temple=0
Wizard_tower=0
Shipement=0
Alchemy_lab=0
Portal=0
Time_machine=0
Antimatter_condenser=0

#Building Price (from the wiki)
Clicker_price=15
Grandma_price=100
Farm_price=1100
Mine_price=12000
Factory_price=130000
Bank_price=1400000
Temple_price=20000000
Wizard_tower_price=330000000
Shipement_price=5100000000
Alchemy_lab_price=75000000000
Portal_price=1000000000000
Time_machine_price=14000000000000
Antimatter_condenser_price=170000000000000






#Upgrade for Building(Multiplier)
Clicker_mult=1
Grandma_mult=1
Farm_mult=1
Mine_mult=1
Factory_mult=1
Bank_mult=1
Temple_mult=1
Wizard_tower_mult=1
Shipement_mult=1
Alchemy_lab_mult=1
Portal_mult=1
Time_machine_mult=1
Antimatter_condenser_mult=1


def update():
    global Cursor_x, Cursor_y, Cursor_click, clicked, Cursor_last, On_cookie, Cookie_nb, FrameCount, milk_state, milk_Level, Mouse_mode, exposant, exposant_nb, exposant_temp, CookiePerSecond

    FrameCount += 1

    if FrameCount > 60:
        FrameCount = 1


    if Mouse_mode == 1:
        Cursor_x = pyxel.MOUSE_POS_X
        Cursor_y = pyxel.MOUSE_POS_Y
    else:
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

    if Cursor_x+6 > 16 and Cursor_x+6 < 48 and Cursor_y > 44 and Cursor_y < 76:
        On_cookie = 1
    else:
        On_cookie = 0

    if On_cookie == 1 and Cursor_click == 1 :
        Cookie_nb += 1

    if FrameCount % 15 == 1:
        milk_state += 1
        if milk_state > 7:
            milk_state = 0

    if Cookie_nb / 1000 > 120 - milk_Level :
        milk_Level = 120 - int(Cookie_nb / 1000)
        if milk_Level < 104:
            milk_Level = 104

    if Cookie_nb > 100000:
        exposant = True
        exposant_temp = Cookie_nb
        exposant_nb=0
        while exposant_temp > 1:
            exposant_nb+=1
            exposant_temp=exposant_temp/10
    




    #print(Cookie_nb)
    #print(milk_Level)
    #print((Cursor_x,Cursor_y))
    #print(FrameCount)
    
    

def draw():
    pyxel.cls(0)

    pyxel.bltm(0,0,0,0,0,160,120)
    # pyxel.blt(x, y, img, u, v, w, h, [transparent color])
    
    if On_cookie == 1 and Cursor_last > 0 :
        pyxel.blt(Cookie_x, Cookie_y, 0, 32, 16, 32, 32, 0)
    elif On_cookie == 1 and Cursor_last < 0:
        pyxel.blt(Cookie_x, Cookie_y, 0, 64, 16, 32, 32, 0)
    else:
        pyxel.blt(Cookie_x, Cookie_y, 0, 0, 16, 32, 32, 0)

    
    if Cursor_click == 1 or Cursor_last > 0:
        pyxel.blt(Cursor_x, Cursor_y, 0, 48, 0, 16, 16, 0)
        
    else:
        pyxel.blt(Cursor_x, Cursor_y, 0, 32, 0, 16, 16, 0)


    pyxel.blt(0, milk_Level, 0, milk_state*16, 48, 16, 16, 0)
    pyxel.blt(16, milk_Level, 0, milk_state*16, 48, 16, 16, 0)
    pyxel.blt(32, milk_Level, 0, milk_state*16, 48, 16, 16, 0)
    pyxel.blt(48, milk_Level, 0, milk_state*16, 48, 16, 16, 0)

    #pyxel.line(16,0,16,120,1)
    #pyxel.line(0,44,160,44,1)
    #pyxel.line(48,0,48,120,1)
    #pyxel.line(0,76,160,76,1)

    #if On_cookie == 1:
        #pyxel.line(Cursor_x+6,0,Cursor_x+6,120,11)
        #pyxel.line(0,Cursor_y,160,Cursor_y,11)
    #else:
        #pyxel.line(Cursor_x+6,0,Cursor_x+6,120,2)
        #pyxel.line(0,Cursor_y,160,Cursor_y,2)

    if exposant == True:
        pyxel.text(20,22,str(round(Cookie_nb/(10**exposant_nb),2)),7)
        pyxel.text(35,22,'e',7)
        pyxel.text(40,22,str(exposant_nb),7)
    else:
       pyxel.text(20,22,str(Cookie_nb),7)

    

    

    


def main():
    pyxel.run(update, draw)

if __name__ == "__main__":
    main()