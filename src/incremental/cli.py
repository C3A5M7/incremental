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
Cookie_per_clic=1

On_cookie=0

Mouse_mode=1

exposant=False
exposant_nb=0
exposant_temp=0

On_settings=0
On_Upgrade_bag=0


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

#Base Cookies per second per building
Clicker_CPS=0.1
Grandma_CPS=1
Farm_CPS=8
Mine_CPS=47
Factory_CPS=260
Bank_CPS=1400
Temple_CPS=7800
Wizard_tower_CPS=44000
Shipement_CPS=260000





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

On_Clicker=0
On_Grandma=0
On_Farm=0
On_Mine=0
On_Factory=0
On_Bank=0
On_Temple=0
On_Wizard_tower=0
On_Shipement=0

Upgrade_menu=0
Setting_menu=0

Total_CPS=Clicker_CPS*Clicker*Clicker_mult + Grandma_CPS*Grandma*Grandma_mult + Farm_CPS*Farm*Farm_mult + Mine_CPS*Mine*Mine_mult + Factory_CPS*Factory*Factory_mult + Bank_CPS*Bank*Bank_mult + Temple_CPS*Temple*Temple_mult + Wizard_tower_CPS*Wizard_tower*Wizard_tower_mult + Shipement_CPS*Shipement*Shipement_mult

def buyable(building,building_price):
    global Cookie_nb
    if building_price <= Cookie_nb :
        Cookie_nb = Cookie_nb - building_price
        return building+1, int(building_price*1.15)
    else:
        return building, building_price
def Update_Cookies(Tot_Cps):
    global Cookie_nb
    Cookie_nb = Cookie_nb + Tot_Cps/60 #Refresh rate 

def Large_number(X,Y,Number):
    if Number > 100000:
        exposant_temp = Number
        exposant_nb=0
        while exposant_temp > 1:
            exposant_nb+=1
            exposant_temp=exposant_temp/10

        pyxel.text(X+1,Y+1,str(round(int(Number)/(10**exposant_nb),2)),0)
        pyxel.text(X+16,Y+1,'e',0)
        pyxel.text(X+21,Y+1,str(exposant_nb),0)
            
        pyxel.text(X,Y,str(round(int(Number)/(10**exposant_nb),2)),7)
        pyxel.text(X+15,Y,'e',7)
        pyxel.text(X+20,Y,str(exposant_nb),7)
        
    
        

    


def update():
    global Cursor_x, Cursor_y, Cursor_click, clicked, Cursor_last, On_cookie, Cookie_nb, FrameCount, milk_state, milk_Level, Mouse_mode, exposant, exposant_nb, exposant_temp, CookiePerSecond
    global Clicker, Grandma, Farm, Mine, Factory, Bank, Temple, Wizard_tower, Shipement, Clicker_price, Grandma_price, Farm_price, Mine_price, Factory_price, Bank_price, Temple_price, Wizard_tower_price, Shipement_price
    global Clicker_mult, Grandma_mult, Farm_mult, Mine_mult, Factory_mult, Bank_mult, Temple_mult, Wizard_tower_mult, Shipement_mult
    global On_Clicker, On_Grandma, On_Farm, On_Mine, On_Factory, On_Bank, On_Temple, On_Wizard_tower, On_Shipement, Upgrade_menu, On_settings, On_Upgrade_bag, Setting_menu, Total_CPS
    global Cookie_per_clic
    FrameCount += 1

    if FrameCount > 60:
        FrameCount = 1


    if Mouse_mode == 1:
        Cursor_x = pyxel.mouse_x - 6
        Cursor_y = pyxel.mouse_y - 2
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
    if pyxel.btnp(pyxel.KEY_E) or On_Upgrade_bag == 1 and Cursor_click == 1 and Setting_menu == 0  or On_Upgrade_bag == 2 and Cursor_click == 1 and Setting_menu == 0:
        if Upgrade_menu == 0:
            Upgrade_menu = 1
            On_Upgrade_bag = 0
        elif Upgrade_menu == 1:
            Upgrade_menu = 0

    if pyxel.btnp(pyxel.KEY_M):
        if Mouse_mode == 0:
            Mouse_mode = 1
        elif Mouse_mode == 1:
            Mouse_mode = 0

    if Upgrade_menu == 0:
        if Cursor_x+6 > 0 and Cursor_x+6 < 16 and Cursor_y > 0 and Cursor_y < 16:
            On_settings = 1
        else:
            On_settings = 0
    if Upgrade_menu == 0:
        if Cursor_x+6 > 143 and Cursor_x+6 < 160 and Cursor_y > 100 and Cursor_y < 120:
            On_Upgrade_bag = 1
        else:
            On_Upgrade_bag = 0

    if Upgrade_menu == 1:
            if Cursor_x+6 > 143 and Cursor_x+6 < 160 and Cursor_y > 100 and Cursor_y < 120:
                On_Upgrade_bag = 2
            else:
                On_Upgrade_bag = 0
    
    if Upgrade_menu == 1:
        if Cursor_x+6 > 16 and Cursor_x+6 < 32 and Cursor_y > 16 and Cursor_y < 32:
            On_Clicker = 1
        else:
            On_Clicker = 0

        if Cursor_x+6 > 16 and Cursor_x+6 < 32 and Cursor_y > 40 and Cursor_y < 56:
            On_Grandma = 1
        else:
            On_Grandma = 0

        if Cursor_x+6 > 16 and Cursor_x+6 < 32 and Cursor_y > 64 and Cursor_y < 80:
            On_Farm = 1
        else:
            On_Farm = 0

        if Cursor_x+6 > 16 and Cursor_x+6 < 32 and Cursor_y > 88 and Cursor_y < 104:
            On_Mine = 1
        else:
            On_Mine = 0

        if Cursor_x+6 > 88 and Cursor_x+6 < 104 and Cursor_y > 16 and Cursor_y < 32:
            On_Factory = 1
        else:
            On_Factory = 0

        if Cursor_x+6 > 88 and Cursor_x+6 < 104 and Cursor_y > 40 and Cursor_y < 56:
            On_Bank = 1
        else:
            On_Bank = 0

        if Cursor_x+6 > 88 and Cursor_x+6 < 104 and Cursor_y > 64 and Cursor_y < 80:
            On_Temple = 1
        else:
            On_Temple = 0

        if Cursor_x+6 > 88 and Cursor_x+6 < 104 and Cursor_y > 88 and Cursor_y < 104:
            On_Wizard_tower = 1
        else:
            On_Wizard_tower = 0

        if Cursor_x+6 > 112 and Cursor_x+6 < 104 and Cursor_y > 92 and Cursor_y < 108:
            On_Shipement = 1
        else:
            On_Shipement = 0


    


    if pyxel.btnp(pyxel.KEY_C) or pyxel.btnp(pyxel.MOUSE_BUTTON_LEFT) :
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

    if On_settings == 1 and Cursor_click == 1 and Upgrade_menu == 0:
        if Setting_menu == 0:
            Setting_menu = 1
        else : 
            Setting_menu = 0

    if On_cookie == 1 and Cursor_click == 1 and Upgrade_menu == 0 and Setting_menu == 0:
        Cookie_nb += Cookie_per_clic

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
    else:
        exposant = False

    if Upgrade_menu == 1:
        if On_Clicker == 1 and Cursor_click == 1:
            Clicker ,Clicker_price = buyable(Clicker,Clicker_price)

        if On_Grandma == 1 and Cursor_click == 1:
            Grandma , Grandma_price = buyable(Grandma,Grandma_price)

        if On_Farm == 1 and Cursor_click == 1:
            Farm , Farm_price = buyable(Farm,Farm_price)

        if On_Mine == 1 and Cursor_click == 1:
            Mine , Mine_price= buyable(Mine,Mine_price)

        if On_Factory == 1 and Cursor_click == 1:
            Factory , Factory_price= buyable(Factory,Factory_price)

        if On_Bank == 1 and Cursor_click == 1:
            Bank , Bank_price= buyable(Bank,Bank_price)

        if On_Temple == 1 and Cursor_click == 1:
            Temple , Temple_price = buyable(Temple,Temple_price)

        if On_Wizard_tower == 1 and Cursor_click == 1:
            Wizard_tower , Wizard_tower_price= buyable(Wizard_tower,Wizard_tower_price)

    Total_CPS=Clicker_CPS*Clicker*Clicker_mult + Grandma_CPS*Grandma*Grandma_mult + Farm_CPS*Farm*Farm_mult + Mine_CPS*Mine*Mine_mult + Factory_CPS*Factory*Factory_mult + Bank_CPS*Bank*Bank_mult + Temple_CPS*Temple*Temple_mult + Wizard_tower_CPS*Wizard_tower*Wizard_tower_mult + Shipement_CPS*Shipement*Shipement_mult
    Update_Cookies(Total_CPS)


    




    #print(Cookie_nb)
    #print(milk_Level)
    print((Cursor_x,Cursor_y))
    #print(FrameCount)
    print(Setting_menu)
    
    

def draw():
    pyxel.cls(0)
    if Setting_menu == 1:
        pyxel.bltm(0,0,0,0,256,160,120)
    elif Upgrade_menu == 1:
        pyxel.bltm(0,0,0,0,128,160,120)
    else:
        pyxel.bltm(0,0,0,0,0,160,120)

    # pyxel.blt(x, y, img, u, v, w, h, [transparent color])
    

    if Upgrade_menu == 0 and Setting_menu == 0:
        if On_cookie == 1 and Cursor_last > 0 :
            pyxel.blt(Cookie_x+2, Cookie_y+2, 0, 96, 16, 32, 32, 7)
            pyxel.blt(Cookie_x, Cookie_y, 0, 32, 16, 32, 32, 0)
        elif On_cookie == 1 and Cursor_last < 0:
            pyxel.blt(Cookie_x+2, Cookie_y+2, 0, 96, 16, 32, 32, 7)
            pyxel.blt(Cookie_x, Cookie_y, 0, 64, 16, 32, 32, 0)
        else:
            pyxel.blt(Cookie_x+2, Cookie_y+2, 0, 96, 16, 32, 32, 7)
            pyxel.blt(Cookie_x, Cookie_y, 0, 0, 16, 32, 32, 0)

        pyxel.blt(0, milk_Level, 0, milk_state*16, 48, 16, 16, 0)
        pyxel.blt(16, milk_Level, 0, milk_state*16, 48, 16, 16, 0)
        pyxel.blt(32, milk_Level, 0, milk_state*16, 48, 16, 16, 0)
        pyxel.blt(48, milk_Level, 0, milk_state*16, 48, 16, 16, 0)
        pyxel.blt(64, milk_Level, 0, milk_state*16, 48, 16, 16, 0)
        pyxel.blt(80, milk_Level, 0, milk_state*16, 48, 10, 16, 0)

        if Upgrade_menu == 0:
            if exposant == True:
                pyxel.text(21,23,str(round(int(Cookie_nb)/(10**exposant_nb),2)),0)
                pyxel.text(36,23,'e',0)
                pyxel.text(41,23,str(exposant_nb),0)
                    
                pyxel.text(20,22,str(round(int(Cookie_nb)/(10**exposant_nb),2)),7)
                pyxel.text(35,22,'e',7)
                pyxel.text(40,22,str(exposant_nb),7)
            else:
                pyxel.text(21,23,str(int(Cookie_nb)),0)
                pyxel.text(20,22,str(int(Cookie_nb)),7)
        

        pyxel.text(119,11,"Stats",0)
        pyxel.text(118,10,"Stats",7)





    if Upgrade_menu == 1:
        if On_Clicker == 1:
            pyxel.blt(16, 16, 0, 32, 128, 16, 16, 0)
        else:
            pyxel.blt(16, 16, 0, 16, 128, 16, 16, 0)

        pyxel.text(41,19,"x",0)
        pyxel.text(46,19,str(Clicker),0)
        pyxel.text(40,18,"x",7)
        pyxel.text(45,18,str(Clicker),7)
        if Cookie_nb >= Clicker_price:
            pyxel.text(41,27,str(Clicker_price),0)
            pyxel.text(40,26,str(Clicker_price),11)
        else:
            pyxel.text(41,27,str(Clicker_price),0)
            pyxel.text(40,26,str(Clicker_price),8)
        




        
        if On_Grandma == 1:
            pyxel.blt(16, 40, 0, 32, 128, 16, 16, 0)
        else:
            pyxel.blt(16, 40, 0, 16, 128, 16, 16, 0)

        pyxel.text(41,43,"x",0)
        pyxel.text(46,43,str(Grandma),0)
        pyxel.text(40,42,"x",7)
        pyxel.text(45,42,str(Grandma),7)
        if Cookie_nb >= Grandma_price:
            pyxel.text(41,51,str(Grandma_price),0)
            pyxel.text(40,50,str(Grandma_price),11)
        else:
            pyxel.text(41,51,str(Grandma_price),0)
            pyxel.text(40,50,str(Grandma_price),8)
        

        if On_Farm == 1:
            pyxel.blt(16, 64, 0, 32, 128, 16, 16, 0)
        else:
            pyxel.blt(16, 64, 0, 16, 128, 16, 16, 0)

        pyxel.text(41,67,"x",0)
        pyxel.text(46,67,str(Farm),0)
        pyxel.text(40,66,"x",7)
        pyxel.text(45,66,str(Farm),7)
        if Cookie_nb >= Farm_price:
            pyxel.text(41,75,str(Farm_price),0)
            pyxel.text(40,74,str(Farm_price),11)
        else:
            pyxel.text(41,75,str(Farm_price),0)
            pyxel.text(40,74,str(Farm_price),8)

        if On_Mine == 1:
            pyxel.blt(16, 88, 0, 32, 128, 16, 16, 0)
        else:
            pyxel.blt(16, 88, 0, 16, 128, 16, 16, 0)

        pyxel.text(41,91,"x",0)
        pyxel.text(46,91,str(Mine),0)
        pyxel.text(40,90,"x",7)
        pyxel.text(45,90,str(Mine),7)
        if Cookie_nb >= Mine_price:
            pyxel.text(41,99,str(Mine_price),0)
            pyxel.text(40,98,str(Mine_price),11)
        else:
            pyxel.text(41,99,str(Mine_price),0)
            pyxel.text(40,98,str(Mine_price),8)


        if On_Factory == 1:
            pyxel.blt(88, 16, 0, 32, 128, 16, 16, 0)
        else:
            pyxel.blt(88, 16, 0, 16, 128, 16, 16, 0)

        pyxel.text(113,19,"x",0)
        pyxel.text(118,19,str(Factory),0)
        pyxel.text(112,18,"x",7)
        pyxel.text(117,18,str(Factory),7)
        if Cookie_nb >= Factory_price:
            pyxel.text(113,27,str(Factory_price),0)
            pyxel.text(112,26,str(Factory_price),11)
        else:
            pyxel.text(113,27,str(Factory_price),0)
            pyxel.text(112,26,str(Factory_price),8)


        if On_Bank == 1:
            pyxel.blt(88, 40, 0, 32, 128, 16, 16, 0)
        else:
            pyxel.blt(88, 40, 0, 16, 128, 16, 16, 0)

        pyxel.text(113,43,"x",0)
        pyxel.text(118,43,str(Bank),0)
        pyxel.text(112,42,"x",7)
        pyxel.text(117,42,str(Bank),7)
        if Cookie_nb >= Bank_price:
            pyxel.text(113,51,str(Bank_price),0)
            pyxel.text(112,50,str(Bank_price),11)
        else:
            pyxel.text(113,51,str(Bank_price),0)
            pyxel.text(112,50,str(Bank_price),8)

        if On_Temple == 1:
            pyxel.blt(88, 64, 0, 32, 128, 16, 16, 0)
        else:
            pyxel.blt(88, 64, 0, 16, 128, 16, 16, 0)

        pyxel.text(113,67,"x",0)
        pyxel.text(118,66,str(Temple),0)
        pyxel.text(112,67,"x",7)
        pyxel.text(117,66,str(Temple),7)
        if Cookie_nb >= Temple_price:
            pyxel.text(113,75,str(Temple_price),0)
            pyxel.text(112,74,str(Temple_price),11)
        else:
            pyxel.text(113,75,str(Temple_price),0)
            pyxel.text(112,74,str(Temple_price),8)

        if On_Wizard_tower == 1:
            pyxel.blt(88, 88, 0, 32, 128, 16, 16, 0)
        else:
            pyxel.blt(88, 88, 0, 16, 128, 16, 16, 0)

        pyxel.text(113,91,"x",0)
        pyxel.text(118,91,str(Wizard_tower),0)
        pyxel.text(112,90,"x",7)
        pyxel.text(117,90,str(Wizard_tower),7)
        if Cookie_nb >= Wizard_tower_price:
            pyxel.text(113,99,str(Wizard_tower_price),0)
            pyxel.text(112,98,str(Wizard_tower_price),11)
        else:
            pyxel.text(113,99,str(Wizard_tower_price),0)
            pyxel.text(112,98,str(Wizard_tower_price),8)

        #if On_Shipement == 1:
            #pyxel.blt(112, 92, 0, 32, 128, 16, 16, 0)
        #else:
            #pyxel.blt(112, 92, 0, 16, 128, 16, 16, 0)
        #pyxel.text(100,98,str(Shipement),7)

    if On_settings == 1:
        pyxel.blt(0, 0, 0, 64, 128, 16, 16, 15)

    if On_Upgrade_bag == 1 and Setting_menu == 0:
        pyxel.blt(144, 104, 0, 96, 128, 16, 16, 15)

    if On_Upgrade_bag == 2 and Setting_menu == 0:
            pyxel.blt(144, 104, 0, 96, 144, 16, 16, 15)

    if Upgrade_menu == 1:
        if exposant == True:
            pyxel.text(21,6,str(round(int(Cookie_nb)/(10**exposant_nb),2)),0)
            pyxel.text(36,6,'e',0)
            pyxel.text(41,6,str(exposant_nb),0)
                
            pyxel.text(20,5,str(round(int(Cookie_nb)/(10**exposant_nb),2)),7)
            pyxel.text(35,5,'e',7)
            pyxel.text(40,5,str(exposant_nb),7)
        else:
            pyxel.text(21,6,str(int(Cookie_nb)),0)
            pyxel.text(20,5,str(int(Cookie_nb)),7)

    if  Upgrade_menu == 0 and Setting_menu == 0: #Stats Texts
        pyxel.text(100,30,"CPS :",7)
        pyxel.text(125,35,str(round(Total_CPS,1)),7)

    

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

    


    if Cursor_click == 1 or Cursor_last > 0:
        pyxel.blt(Cursor_x, Cursor_y, 0, 32, 144, 16, 16, 7)
        pyxel.blt(Cursor_x, Cursor_y, 0, 48, 0, 16, 16, 0)   
        
    else:
        pyxel.blt(Cursor_x, Cursor_y, 0, 32, 144, 16, 16, 7)
        pyxel.blt(Cursor_x, Cursor_y, 0, 32, 0, 16, 16, 0)

    

    

    


def main():
    pyxel.run(update, draw)

if __name__ == "__main__":
    main()