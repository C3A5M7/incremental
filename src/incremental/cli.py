import pyxel
from random import *
from time import *
import json
from pathlib import Path

pyxel.init(160, 120, "Incremental", 60) # setup window
pyxel.load("Sprite.pyxres")

SAVE_DIR = Path(pyxel.user_data_dir("C3A5M7", "Incremental"))
SAVE_FILE = SAVE_DIR / "savegame.json"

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


Start_time = time()
Playtime = 0
Seconds=0
Minutes=0
Hours=0

All_time_cookies = 0

On_Upgrade_arrow=0

Active_golden_cookie = 0
Golden_cookie_timer = 5*60*60 #5min timer
Golden_cookie_last=0 #Time of the cookie on screen
Golden_cookie_X=0
Golden_cookie_Y=0

On_Golden_Cookie=0

Golden_cookie_effect_time=0 #77 sec

Golden_cookie_type = 0 # 1 = X7 2 = X777 for click 3 = Total Cps * 900 secs


Music = 1
Sound_effect=1
Dev_mode=0
On_setting_1=0
On_setting_2=0
On_setting_3=0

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





#Upgrade for Building(Multiplier). All Upgrade make x2 
Clicker_mult=1
Grandma_mult=1
Farm_mult=1
Mine_mult=1
Factory_mult=1
Bank_mult=1
Temple_mult=1
Wizard_tower_mult=1
Shipement_mult=1

Nb_Clicker_UP=0
Nb_Grandma_UP=0
Nb_Farm_UP=0
Nb_Mine_UP=0
Nb_Factory_UP=0
Nb_Bank_UP=0
Nb_Temple_UP=0
Nb_Wizard_UP=0
Nb_Shipement_UP=0

#Price of the Upgrade for buildings
Clicker_price_UP=100
Grandma_price_UP=1000
Farm_price_UP=11000
Mine_price_UP=120000
Factory_price_UP=1300000
Bank_price_UP=14000000
Temple_price_UP=200000000
Wizard_tower_price_UP=3300000000
Shipement_price_UP=51000000000

On_Clicker=0
On_Grandma=0
On_Farm=0
On_Mine=0
On_Factory=0
On_Bank=0
On_Temple=0
On_Wizard_tower=0
On_Shipement=0

On_Clicker_UP=0
On_Grandma_UP=0
On_Farm_UP=0
On_Mine_UP=0
On_Factory_UP=0
On_Bank_UP=0
On_Temple_UP=0
On_Wizard_tower_UP=0
On_Shipement_UP=0

Upgrade_menu=0
Setting_menu=0

Clicker_Save = [Clicker,Clicker_price,Clicker_CPS,Clicker_mult,Nb_Clicker_UP,Clicker_price_UP]
Grandma_Save = [Grandma,Grandma_price,Grandma_CPS,Grandma_mult,Nb_Grandma_UP,Grandma_price_UP]
Farm_Save = [Farm,Farm_price,Farm_CPS,Farm_mult,Nb_Farm_UP,Farm_price_UP]
Mine_Save = [Mine,Mine_price,Mine_CPS,Mine_mult,Nb_Mine_UP,Mine_price_UP]
Factory_Save = [Factory,Factory_price,Factory_CPS,Factory_mult,Nb_Factory_UP,Factory_price_UP]
Bank_Save = [Bank,Bank_price,Bank_CPS,Bank_mult,Nb_Bank_UP,Bank_price_UP]
Temple_Save = [Temple,Temple_price,Temple_CPS,Temple_mult,Nb_Temple_UP,Temple_price_UP]
Wizard_tower_Save = [Wizard_tower,Wizard_tower_price,Wizard_tower_CPS,Wizard_tower_mult,Nb_Wizard_UP,Wizard_tower_price_UP]
Shipement_Save = [Shipement,Shipement_price,Shipement_CPS,Shipement_mult,Nb_Shipement_UP,Shipement_price_UP]

Save = [milk_state,Cookie_nb,CookiePerSecond,Cookie_per_clic,Start_time,Playtime,Seconds,Minutes,Hours,All_time_cookies,Music,Sound_effect,Clicker_Save,Grandma_Save,Farm_Save,Mine_Save,Factory_Save,Bank_Save,Temple_Save,Wizard_tower_Save,Shipement_Save]


On_save=0
On_load=0


Total_CPS=Clicker_CPS*Clicker*Clicker_mult + Grandma_CPS*Grandma*Grandma_mult + Farm_CPS*Farm*Farm_mult + Mine_CPS*Mine*Mine_mult + Factory_CPS*Factory*Factory_mult + Bank_CPS*Bank*Bank_mult + Temple_CPS*Temple*Temple_mult + Wizard_tower_CPS*Wizard_tower*Wizard_tower_mult + Shipement_CPS*Shipement*Shipement_mult

def buyable(building,building_price):
    global Cookie_nb
    if building_price <= Cookie_nb :
        if Sound_effect == 1:
            pyxel.play(0,42)
        Cookie_nb = Cookie_nb - building_price
        return building+1, int(building_price*1.15)
    else:
        if Sound_effect == 1:
            pyxel.play(0,44)
        return building, building_price

def buyable_UP(building_UP,building_UP_price,Nb):
    global Cookie_nb
    if building_UP_price <= Cookie_nb :
        if Sound_effect == 1:
            pyxel.play(0,42)
        Cookie_nb = Cookie_nb - building_UP_price
        if Nb > 3:
            return building_UP*10, int(building_UP_price*10), Nb+1
        else:
            return building_UP*2, int(building_UP_price*5), Nb+1
    else:
        if Sound_effect == 1:
            pyxel.play(0,44)
        return building_UP, building_UP_price, Nb
        
def Update_Cookies(Tot_Cps):
    global Cookie_nb, All_time_cookies
    Cookie_nb = Cookie_nb + Tot_Cps/60 #Refresh rate 
    All_time_cookies = All_time_cookies +Tot_Cps/60

def Large_number(X,Y,Number,Color):
    if Number > 100000:
        exposant_temp = Number
        exposant_nb=0
        while exposant_temp > 10:
            exposant_nb+=1
            exposant_temp=exposant_temp/10

        pyxel.text(X+1,Y+1,str(round(int(Number)/(10**exposant_nb),2)),0)
        pyxel.text(X+17,Y+1,'e',0)
        pyxel.text(X+21,Y+1,str(exposant_nb),0)
            
        pyxel.text(X,Y,str(round(int(Number)/(10**exposant_nb),2)),Color)
        pyxel.text(X+16,Y,'e',Color)
        pyxel.text(X+20,Y,str(exposant_nb),Color)
    else:
        pyxel.text(X+1,Y+1,str(round(Number,1)),0)
        pyxel.text(X,Y,str(round(Number,1)),Color)

def save(state: dict):
    SAVE_DIR.mkdir(parents=True, exist_ok=True)
    tmp_file = SAVE_FILE.with_suffix(".tmp")
    tmp_file.write_text(json.dumps(state, indent=2), encoding="utf-8")
    tmp_file.replace(SAVE_FILE)
    print(SAVE_DIR)
    print(SAVE_FILE)

def load():
    print(SAVE_DIR)
    print(SAVE_FILE)
    if not SAVE_FILE.exists():
        return None
    try:
        return json.loads(SAVE_FILE.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return None

    
# def load_save(Save_text):
#     global Clicker_Save, Grandma_Save, Farm_Save, Mine_Save, Factory_Save, Bank_Save, Temple_Save, Wizard_tower_Save, Shipement_Save 
#     global Clicker,Clicker_price,Clicker_CPS,Clicker_mult,Nb_Clicker_UP,Clicker_price_UP
#     global Grandma,Grandma_price,Grandma_CPS,Grandma_mult,Nb_Grandma_UP,Grandma_price_UP
#     global Farm,Farm_price,Farm_CPS,Farm_mult,Nb_Farm_UP,Farm_price_UP
#     global Mine,Mine_price,Mine_CPS,Mine_mult,Nb_Mine_UP,Mine_price_UP
#     global Factory,Factory_price,Factory_CPS,Factory_mult,Nb_Factory_UP,Factory_price_UP
#     global Bank,Bank_price,Bank_CPS,Bank_mult,Nb_Bank_UP,Bank_price_UP
#     global Temple,Temple_price,Temple_CPS,Temple_mult,Nb_Temple_UP,Temple_price_UP
#     global Wizard_tower,Wizard_tower_price,Wizard_tower_CPS,Wizard_tower_mult,Nb_Wizard_UP,Wizard_tower_price_UP
#     global Shipement,Shipement_price,Shipement_CPS,Shipement_mult,Nb_Shipement_UP,Shipement_price_UP
#     global milk_state,Cookie_nb,CookiePerSecond,Cookie_per_clic,Start_time,Playtime,Seconds,Minutes,Hours,All_time_cookies,Music,Sound_effect

#     milk_state = Save_text[0]
#     Cookie_nb = Save_text[1]
#     CookiePerSecond = Save_text[2]
#     Cookie_per_clic = Save_text[3]
#     Start_time = Save_text[4]
#     Playtime = Save_text[5]
#     Seconds = Save_text[6]
#     Minutes = Save_text[7]
#     Hours = Save_text[8]
#     All_time_cookies = Save_text[9]
#     Music = Save_text[10]
#     Sound_effect = Save_text[11]

#     Clicker_Save = Save_text[12]
#     Grandma_Save = Save_text[13]
#     Farm_Save = Save_text[14]
#     Mine_Save = Save_text[15]
#     Factory_Save = Save_text[16]
#     Bank_Save = Save_text[17]
#     Temple_Save = Save_text[18]
#     Wizard_tower_Save = Save_text[19]
#     Shipement_Save = Save_text[20]

#     Clicker = Clicker_Save[0]
#     Clicker_price = Clicker_Save[1]
#     Clicker_CPS = Clicker_Save[2]
#     Clicker_mult = Clicker_Save[3]
#     Nb_Clicker_UP = Clicker_Save[4]
#     Clicker_price_UP = Clicker_Save[5]

#     Grandma = Grandma_Save[0]
#     Grandma_price = Grandma_Save[1]
#     Grandma_CPS = Grandma_Save[2]
#     Grandma_mult = Grandma_Save[3]
#     Nb_Grandma_UP = Grandma_Save[4]
#     Grandma_price_UP = Grandma_Save[5]

#     Farm = Farm_Save[0]
#     Farm_price = Farm_Save[1]
#     Farm_CPS = Farm_Save[2]
#     Farm_mult = Farm_Save[3]
#     Nb_Farm_UP = Farm_Save[4]
#     Farm_price_UP = Farm_Save[5]

#     Mine = Mine_Save[0]
#     Mine_price = Mine_Save[1]
#     Mine_CPS = Mine_Save[2]
#     Mine_mult = Mine_Save[3]
#     Nb_Mine_UP = Mine_Save[4]
#     Mine_price_UP = Mine_Save[5]

#     Factory = Factory_Save[0]
#     Factory_price = Factory_Save[1]
#     Factory_CPS = Factory_Save[2]
#     Factory_mult = Factory_Save[3]
#     Nb_Factory_UP = Factory_Save[4]
#     Factory_price_UP = Factory_Save[5]

#     Bank = Bank_Save[0]
#     Bank_price = Bank_Save[1]
#     Bank_CPS = Bank_Save[2]
#     Bank_mult = Bank_Save[3]
#     Nb_Bank_UP = Bank_Save[4]
#     Bank_price_UP = Bank_Save[5]

#     Temple = Temple_Save[0]
#     Temple_price = Temple_Save[1]
#     Temple_CPS = Temple_Save[2]
#     Temple_mult = Temple_Save[3]
#     Nb_Temple_UP = Temple_Save[4]
#     Temple_price_UP = Temple_Save[5]

#     Wizard_tower = Wizard_tower_Save[0]
#     Wizard_tower_price = Wizard_tower_Save[1]
#     Wizard_tower_CPS = Wizard_tower_Save[2]
#     Wizard_tower_mult = Wizard_tower_Save[3]
#     Nb_Wizard_UP = Wizard_tower_Save[4]
#     Wizard_tower_price_UP = Wizard_tower_Save[5]

#     Shipement = Shipement_Save[0]
#     Shipement_price = Shipement_Save[1]
#     Shipement_CPS = Shipement_Save[2]
#     Shipement_mult = Shipement_Save[3]
#     Nb_Shipement_UP = Shipement_Save[4]
#     Shipement_price_UP = Shipement_Save[5]





    
        

    


def update():
    global Cursor_x, Cursor_y, Cursor_click, clicked, Cursor_last, On_cookie, Cookie_nb, FrameCount, milk_state, milk_Level, Mouse_mode, exposant, exposant_nb, exposant_temp, CookiePerSecond
    global Clicker, Grandma, Farm, Mine, Factory, Bank, Temple, Wizard_tower, Shipement, Clicker_price, Grandma_price, Farm_price, Mine_price, Factory_price, Bank_price, Temple_price, Wizard_tower_price, Shipement_price
    global Clicker_mult, Grandma_mult, Farm_mult, Mine_mult, Factory_mult, Bank_mult, Temple_mult, Wizard_tower_mult, Shipement_mult
    global On_Clicker, On_Grandma, On_Farm, On_Mine, On_Factory, On_Bank, On_Temple, On_Wizard_tower, On_Shipement, Upgrade_menu, On_settings, On_Upgrade_bag, Setting_menu, Total_CPS
    global Cookie_per_clic, All_time_cookies, Active_golden_cookie, Golden_cookie_timer, Golden_cookie_last, Golden_cookie_X, Golden_cookie_Y, On_Golden_Cookie
    global Golden_cookie_effect_time, Golden_cookie_type, Music, Sound_effect, Dev_mode, On_setting_1, On_setting_2, On_setting_3, Start_time, Seconds, Minutes, Hours, Playtime, On_Upgrade_arrow
    global Clicker_mult_UP, Grandma_mult_UP, Farm_mult_UP, Mine_mult_UP, Factory_mult_UP, Bank_mult_UP, Temple_mult_UP, Wizard_tower_mult_UP, Shipement_mult_UP
    global On_Clicker_UP, On_Grandma_UP, On_Farm_UP, On_Mine_UP, On_Factory_UP, On_Bank_UP, On_Temple_UP, On_Wizard_tower_UP, On_Shipement_UP
    global Clicker_price_UP, Grandma_price_UP, Farm_price_UP, Mine_price_UP, Factory_price_UP, Bank_price_UP, Temple_price_UP, Wizard_tower_price_UP, Shipement_price_UP
    global Nb_Clicker_UP, Nb_Grandma_UP, Nb_Farm_UP, Nb_Mine_UP, Nb_Factory_UP, Nb_Bank_UP, Nb_Temple_UP, Nb_Wizard_UP, Nb_Shipement_UP
    global On_save, On_load, Save, Clicker_Save, Grandma_Save, Farm_Save, Mine_Save, Factory_Save, Bank_Save, Temple_Save, Wizard_tower_Save, Shipement_Save
    global Clicker_CPS, Grandma_CPS, Farm_CPS, Mine_CPS, Factory_CPS, Bank_CPS, Temple_CPS, Wizard_tower_CPS, Shipement_CPS

    FrameCount += 1

    if FrameCount > 60:
        FrameCount = 1

    Golden_cookie_timer-=1
    Golden_cookie_last-=1
    Golden_cookie_effect_time-=1

    if Golden_cookie_timer < 0 :
        Golden_cookie_X = randint(30,130)
        Golden_cookie_Y = randint(30,90)
        Active_golden_cookie = 1
        Golden_cookie_timer = 5*60*60
        Golden_cookie_last = 600

    Playtime = time() - Start_time
    Seconds = int((Playtime//1)%60)
    Minutes = int((Playtime//60)%60)
    Hours = int(Playtime//3600)

    if Clicker > 0:
        Cookie_per_clic=Clicker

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
            if Cursor_y > 110:
                Cursor_y =110
    if On_Upgrade_bag == 1 and Cursor_click == 1 and Setting_menu == 0  or On_Upgrade_bag == 2 and Cursor_click == 1 and Setting_menu == 0:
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

    if Upgrade_menu == 0:
        if Cursor_x+6 > 127 and Cursor_x+6 < 144 and Cursor_y > 100 and Cursor_y < 120:
            On_Upgrade_arrow = 1
        else:
            On_Upgrade_arrow = 0

    if Upgrade_menu == 2:
        if Cursor_x+6 > 127 and Cursor_x+6 < 144 and Cursor_y > 100 and Cursor_y < 120:
            On_Upgrade_arrow = 1
        else:
            On_Upgrade_arrow = 0

    if On_Upgrade_arrow == 1 and Upgrade_menu == 0 and Setting_menu == 0 and Cursor_click == 1:
        Upgrade_menu = 2


    elif On_Upgrade_arrow == 1 and Upgrade_menu == 2 and Setting_menu == 0 and Cursor_click == 1:
        Upgrade_menu = 0

    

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

    if Upgrade_menu == 2:
        if Cursor_x+6 > 16 and Cursor_x+6 < 32 and Cursor_y > 16 and Cursor_y < 32:
            On_Clicker_UP = 1
        else:
            On_Clicker_UP = 0

        if Cursor_x+6 > 16 and Cursor_x+6 < 32 and Cursor_y > 40 and Cursor_y < 56:
            On_Grandma_UP = 1
        else:
            On_Grandma_UP = 0

        if Cursor_x+6 > 16 and Cursor_x+6 < 32 and Cursor_y > 64 and Cursor_y < 80:
            On_Farm_UP = 1
        else:
            On_Farm_UP = 0

        if Cursor_x+6 > 16 and Cursor_x+6 < 32 and Cursor_y > 88 and Cursor_y < 104:
            On_Mine_UP = 1
        else:
            On_Mine_UP = 0

        if Cursor_x+6 > 88 and Cursor_x+6 < 104 and Cursor_y > 16 and Cursor_y < 32:
            On_Factory_UP = 1
        else:
            On_Factory_UP = 0

        if Cursor_x+6 > 88 and Cursor_x+6 < 104 and Cursor_y > 40 and Cursor_y < 56:
            On_Bank_UP = 1
        else:
            On_Bank_UP = 0

        if Cursor_x+6 > 88 and Cursor_x+6 < 104 and Cursor_y > 64 and Cursor_y < 80:
            On_Temple_UP = 1
        else:
            On_Temple_UP = 0

        if Cursor_x+6 > 88 and Cursor_x+6 < 104 and Cursor_y > 88 and Cursor_y < 104:
            On_Wizard_tower_UP = 1
        else:
            On_Wizard_tower_UP = 0

        if Cursor_x+6 > 112 and Cursor_x+6 < 104 and Cursor_y > 92 and Cursor_y < 108:
            On_Shipement_UP = 1
        else:
            On_Shipement_UP = 0

    if Upgrade_menu == 0 and Setting_menu == 0 :
        if Cursor_x+6 > Golden_cookie_X and Cursor_x+6 < Golden_cookie_X+16 and Cursor_y > Golden_cookie_Y and Cursor_y < Golden_cookie_Y+16 and Golden_cookie_last > 0:
            On_Golden_Cookie = 1
        else:
            On_Golden_Cookie = 0 

        





    if pyxel.btnp(pyxel.KEY_C) and Mouse_mode == 0 or pyxel.btnp(pyxel.MOUSE_BUTTON_LEFT) and Mouse_mode == 1 :
        Cursor_click = 1
        Cursor_last = 6
        if Sound_effect == 1:
            pyxel.play(0,40)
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

    if On_cookie == 1 and Cursor_click == 1 and Upgrade_menu == 0 and Setting_menu == 0 and  Golden_cookie_type==2 and Golden_cookie_effect_time > 0:
        Cookie_nb += Cookie_per_clic*777
        All_time_cookies += Cookie_per_clic*777
    elif On_cookie == 1 and Cursor_click == 1 and Upgrade_menu == 0 and Setting_menu == 0:
        Cookie_nb += Cookie_per_clic
        All_time_cookies += Cookie_per_clic

    if FrameCount % 15 == 1:
        milk_state += 1
        if milk_state > 7:
            milk_state = 0

    
    milk_Level = 120 - int(All_time_cookies / 1000)
    if milk_Level < 104:
        milk_Level = 104

    if Cookie_nb > 100000:
        exposant = True
        exposant_temp = Cookie_nb
        exposant_nb=0
        while exposant_temp > 10:
            exposant_nb+=1
            exposant_temp=exposant_temp/10
    else:
        exposant = False


    if On_Golden_Cookie == 1 and Upgrade_menu == 0 and Setting_menu == 0 and Golden_cookie_effect_time < 0 and Cursor_click == 1:
        if Sound_effect == 1:
            pyxel.play(0,41)
        Golden_cookie_type = randint(1,3)
        if Golden_cookie_type == 1:   
            Golden_cookie_effect_time = 4620
        elif Golden_cookie_type == 2:
            Golden_cookie_effect_time = 780
        else:
            Golden_cookie_effect_time = 0
            Total_CPS = Clicker_CPS*Clicker*Clicker_mult + Grandma_CPS*Grandma*Grandma_mult + Farm_CPS*Farm*Farm_mult + Mine_CPS*Mine*Mine_mult + Factory_CPS*Factory*Factory_mult + Bank_CPS*Bank*Bank_mult + Temple_CPS*Temple*Temple_mult + Wizard_tower_CPS*Wizard_tower*Wizard_tower_mult + Shipement_CPS*Shipement*Shipement_mult
            Total_CPS = Total_CPS * 900
            Cookie_nb = Cookie_nb + Total_CPS
            All_time_cookies = All_time_cookies + Total_CPS
            Total_CPS = Clicker_CPS*Clicker*Clicker_mult + Grandma_CPS*Grandma*Grandma_mult + Farm_CPS*Farm*Farm_mult + Mine_CPS*Mine*Mine_mult + Factory_CPS*Factory*Factory_mult + Bank_CPS*Bank*Bank_mult + Temple_CPS*Temple*Temple_mult + Wizard_tower_CPS*Wizard_tower*Wizard_tower_mult + Shipement_CPS*Shipement*Shipement_mult
            
        Active_golden_cookie = 0
        Golden_cookie_last = 0
        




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

    if Upgrade_menu == 2:
        if On_Clicker_UP == 1 and Cursor_click == 1:
            Clicker_mult ,Clicker_price_UP , Nb_Clicker_UP= buyable_UP(Clicker_mult,Clicker_price_UP,Nb_Clicker_UP)

        if On_Grandma_UP == 1 and Cursor_click == 1:
            Grandma_mult , Grandma_price_UP ,Nb_Grandma_UP= buyable_UP(Grandma_mult,Grandma_price_UP,Nb_Grandma_UP)

        if On_Farm_UP == 1 and Cursor_click == 1:
            Farm_mult , Farm_price_UP , Nb_Farm_UP= buyable_UP(Farm_mult,Farm_price_UP,Nb_Farm_UP)

        if On_Mine_UP == 1 and Cursor_click == 1:
            Mine_mult , Mine_price_UP ,Nb_Mine_UP= buyable_UP(Mine_mult,Mine_price_UP,Nb_Mine_UP)

        if On_Factory_UP == 1 and Cursor_click == 1:
            Factory_mult , Factory_price_UP ,Nb_Factory_UP= buyable_UP(Factory_mult,Factory_price_UP,Nb_Factory_UP)

        if On_Bank_UP == 1 and Cursor_click == 1:
            Bank_mult , Bank_price_UP,Nb_Bank_UP= buyable_UP(Bank_mult,Bank_price_UP,Nb_Bank_UP)

        if On_Temple_UP == 1 and Cursor_click == 1:
            Temple_mult , Temple_price_UP , Nb_Temple_UP= buyable_UP(Temple_mult,Temple_price_UP,Nb_Temple_UP)

        if On_Wizard_tower_UP == 1 and Cursor_click == 1:
            Wizard_tower_mult , Wizard_tower_price, Nb_Wizard_UP= buyable_UP(Wizard_tower_mult,Wizard_tower_price_UP,Nb_Wizard_UP)


    if Upgrade_menu == 0 and Setting_menu == 1:
        if Cursor_x+6 > 104 and Cursor_x+6 < 120 and Cursor_y > 35 and Cursor_y < 42:
            On_setting_1 = 1
        else : 
            On_setting_1 = 0

        if Cursor_x+6 > 104 and Cursor_x+6 < 120 and Cursor_y > 75 and Cursor_y < 82:
            On_setting_2 = 1
        else : 
            On_setting_2 = 0

        if Cursor_x+6 > 24 and Cursor_x+6 < 40 and Cursor_y > 96 and Cursor_y < 112:
            On_save = 1
        else:
            On_save = 0

        if Cursor_x+6 > 48 and Cursor_x+6 < 64 and Cursor_y > 96 and Cursor_y < 112:
            On_load = 1
        else:
            On_load = 0

    if On_save == 1 and Cursor_click == 1:
        Clicker_Save = [Clicker, Clicker_price, Clicker_CPS, Clicker_mult, Nb_Clicker_UP, Clicker_price_UP]
        Grandma_Save = [Grandma, Grandma_price, Grandma_CPS, Grandma_mult, Nb_Grandma_UP, Grandma_price_UP]
        Farm_Save = [Farm, Farm_price, Farm_CPS, Farm_mult, Nb_Farm_UP, Farm_price_UP]
        Mine_Save = [Mine, Mine_price, Mine_CPS, Mine_mult, Nb_Mine_UP, Mine_price_UP]
        Factory_Save = [Factory, Factory_price, Factory_CPS, Factory_mult, Nb_Factory_UP, Factory_price_UP]
        Bank_Save = [Bank, Bank_price, Bank_CPS, Bank_mult, Nb_Bank_UP, Bank_price_UP]
        Temple_Save = [Temple, Temple_price, Temple_CPS, Temple_mult, Nb_Temple_UP, Temple_price_UP]
        Wizard_tower_Save = [Wizard_tower, Wizard_tower_price, Wizard_tower_CPS, Wizard_tower_mult, Nb_Wizard_UP, Wizard_tower_price_UP]
        Shipement_Save = [Shipement, Shipement_price, Shipement_CPS, Shipement_mult, Nb_Shipement_UP, Shipement_price_UP]

        Save = [
            milk_state, Cookie_nb, CookiePerSecond, Cookie_per_clic,
            Start_time, Playtime, Seconds, Minutes, Hours, All_time_cookies,
            Music, Sound_effect,
            Clicker_Save, Grandma_Save, Farm_Save, Mine_Save, Factory_Save,
            Bank_Save, Temple_Save, Wizard_tower_Save, Shipement_Save
        ]
        save(Save)

    if On_load == 1 and Cursor_click == 1:
        loaded = load()
        if loaded is not None:
            (
                milk_state, Cookie_nb, CookiePerSecond, Cookie_per_clic,
                Start_time, Playtime, Seconds, Minutes, Hours, All_time_cookies,
                Music, Sound_effect,
                Clicker_Save, Grandma_Save, Farm_Save, Mine_Save, Factory_Save,
                Bank_Save, Temple_Save, Wizard_tower_Save, Shipement_Save
            ) = loaded

            Clicker, Clicker_price, Clicker_CPS, Clicker_mult, Nb_Clicker_UP, Clicker_price_UP = Clicker_Save
            Grandma, Grandma_price, Grandma_CPS, Grandma_mult, Nb_Grandma_UP, Grandma_price_UP = Grandma_Save
            Farm, Farm_price, Farm_CPS, Farm_mult, Nb_Farm_UP, Farm_price_UP = Farm_Save
            Mine, Mine_price, Mine_CPS, Mine_mult, Nb_Mine_UP, Mine_price_UP = Mine_Save
            Factory, Factory_price, Factory_CPS, Factory_mult, Nb_Factory_UP, Factory_price_UP = Factory_Save
            Bank, Bank_price, Bank_CPS, Bank_mult, Nb_Bank_UP, Bank_price_UP = Bank_Save
            Temple, Temple_price, Temple_CPS, Temple_mult, Nb_Temple_UP, Temple_price_UP = Temple_Save
            Wizard_tower, Wizard_tower_price, Wizard_tower_CPS, Wizard_tower_mult, Nb_Wizard_UP, Wizard_tower_price_UP = Wizard_tower_Save
            Shipement, Shipement_price, Shipement_CPS, Shipement_mult, Nb_Shipement_UP, Shipement_price_UP = Shipement_Save


    if Upgrade_menu == 0 and Setting_menu == 1:
        if On_setting_1 == 1 and Cursor_click == 1:
            if Music == 1 :
                Music = 0
            elif Music == 0:
                Music = 1

        if On_setting_2 == 1 and Cursor_click == 1:
            if Sound_effect == 1 :
                Sound_effect = 0
            elif Sound_effect == 0:
                Sound_effect = 1
            

    if Golden_cookie_effect_time > 0 and Golden_cookie_type==1 :
        Total_CPS = Clicker_CPS*Clicker*Clicker_mult + Grandma_CPS*Grandma*Grandma_mult + Farm_CPS*Farm*Farm_mult + Mine_CPS*Mine*Mine_mult + Factory_CPS*Factory*Factory_mult + Bank_CPS*Bank*Bank_mult + Temple_CPS*Temple*Temple_mult + Wizard_tower_CPS*Wizard_tower*Wizard_tower_mult + Shipement_CPS*Shipement*Shipement_mult
        Total_CPS = Total_CPS * 7
    else:
        Total_CPS=Clicker_CPS*Clicker*Clicker_mult + Grandma_CPS*Grandma*Grandma_mult + Farm_CPS*Farm*Farm_mult + Mine_CPS*Mine*Mine_mult + Factory_CPS*Factory*Factory_mult + Bank_CPS*Bank*Bank_mult + Temple_CPS*Temple*Temple_mult + Wizard_tower_CPS*Wizard_tower*Wizard_tower_mult + Shipement_CPS*Shipement*Shipement_mult
    Update_Cookies(Total_CPS)


    


    




    #print(Cookie_nb)
    #print(milk_Level)
    #print((Cursor_x+6,Cursor_y))
    #print((Golden_cookie_X,Golden_cookie_Y))
    #print(Upgrade_menu)
    #print((On_save,On_load))
    
    

def draw():
    pyxel.cls(0)
    if Setting_menu == 1:
        pyxel.bltm(0,0,0,0,256,160,120)
    elif Upgrade_menu == 1:
        pyxel.bltm(0,0,0,0,128,160,120)
    elif Upgrade_menu == 2:
        pyxel.bltm(0,0,0,0,384,160,120)
    else:
        if Golden_cookie_effect_time > 0:
            pyxel.bltm(0,0,0,192,0,160,120)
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
                pyxel.text(37,23,'e',0)
                pyxel.text(41,23,str(exposant_nb),0)
                    
                pyxel.text(20,22,str(round(int(Cookie_nb)/(10**exposant_nb),2)),7)
                pyxel.text(36,22,'e',7)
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
            Large_number(40,26,Clicker_price,11)
        else:
            Large_number(40,26,Clicker_price,8)
        




        
        if On_Grandma == 1:
            pyxel.blt(16, 40, 0, 32, 128, 16, 16, 0)
        else:
            pyxel.blt(16, 40, 0, 16, 128, 16, 16, 0)

        pyxel.text(41,43,"x",0)
        pyxel.text(46,43,str(Grandma),0)
        pyxel.text(40,42,"x",7)
        pyxel.text(45,42,str(Grandma),7)
        if Cookie_nb >= Grandma_price:
            Large_number(40,50,Grandma_price,11)
        else:
            Large_number(40,50,Grandma_price,8)
        

        if On_Farm == 1:
            pyxel.blt(16, 64, 0, 32, 128, 16, 16, 0)
        else:
            pyxel.blt(16, 64, 0, 16, 128, 16, 16, 0)

        pyxel.text(41,67,"x",0)
        pyxel.text(46,67,str(Farm),0)
        pyxel.text(40,66,"x",7)
        pyxel.text(45,66,str(Farm),7)
        if Cookie_nb >= Farm_price:
            Large_number(40,74,Farm_price,11)
        else:
            Large_number(40,74,Farm_price,8)

        if On_Mine == 1:
            pyxel.blt(16, 88, 0, 32, 128, 16, 16, 0)
        else:
            pyxel.blt(16, 88, 0, 16, 128, 16, 16, 0)

        pyxel.text(41,91,"x",0)
        pyxel.text(46,91,str(Mine),0)
        pyxel.text(40,90,"x",7)
        pyxel.text(45,90,str(Mine),7)
        if Cookie_nb >= Mine_price:
            Large_number(40,98,Mine_price,11)
        else:
            Large_number(40,98,Mine_price,8)


        if On_Factory == 1:
            pyxel.blt(88, 16, 0, 32, 128, 16, 16, 0)
        else:
            pyxel.blt(88, 16, 0, 16, 128, 16, 16, 0)

        pyxel.text(113,19,"x",0)
        pyxel.text(118,19,str(Factory),0)
        pyxel.text(112,18,"x",7)
        pyxel.text(117,18,str(Factory),7)
        if Cookie_nb >= Factory_price:
            Large_number(112,26,Factory_price,11)
        else:
            Large_number(112,26,Factory_price,8)


        if On_Bank == 1:
            pyxel.blt(88, 40, 0, 32, 128, 16, 16, 0)
        else:
            pyxel.blt(88, 40, 0, 16, 128, 16, 16, 0)

        pyxel.text(113,43,"x",0)
        pyxel.text(118,43,str(Bank),0)
        pyxel.text(112,42,"x",7)
        pyxel.text(117,42,str(Bank),7)
        if Cookie_nb >= Bank_price:
            Large_number(112,50,Bank_price,11)
        else:
            Large_number(112,50,Bank_price,8)

        if On_Temple == 1:
            pyxel.blt(88, 64, 0, 32, 128, 16, 16, 0)
        else:
            pyxel.blt(88, 64, 0, 16, 128, 16, 16, 0)

        pyxel.text(113,67,"x",0)
        pyxel.text(118,66,str(Temple),0)
        pyxel.text(112,67,"x",7)
        pyxel.text(117,66,str(Temple),7)
        if Cookie_nb >= Temple_price:
            Large_number(112,74,Temple_price,11)
        else:
            Large_number(112,74,Temple_price,8)

        if On_Wizard_tower == 1:
            pyxel.blt(88, 88, 0, 32, 128, 16, 16, 0)
        else:
            pyxel.blt(88, 88, 0, 16, 128, 16, 16, 0)

        pyxel.text(113,91,"x",0)
        pyxel.text(118,91,str(Wizard_tower),0)
        pyxel.text(112,90,"x",7)
        pyxel.text(117,90,str(Wizard_tower),7)
        if Cookie_nb >= Wizard_tower_price:
            Large_number(112,98,Wizard_tower_price,11)
        else:
            Large_number(112,98,Wizard_tower_price,8)


    if Upgrade_menu == 2:
        if On_Clicker_UP == 1:
            pyxel.blt(16, 16, 0, 32, 128, 16, 16, 0)
        else:
            pyxel.blt(16, 16, 0, 16, 128, 16, 16, 0)

        pyxel.text(41,19,"x",0)
        pyxel.text(46,19,str(Nb_Clicker_UP),0)
        pyxel.text(40,18,"x",7)
        pyxel.text(45,18,str(Nb_Clicker_UP),7)
        if Cookie_nb >= Clicker_price_UP:
            Large_number(40,26,Clicker_price_UP,11)
        else:
            Large_number(40,26,Clicker_price_UP,8)
        




        
        if On_Grandma_UP == 1:
            pyxel.blt(16, 40, 0, 32, 128, 16, 16, 0)
        else:
            pyxel.blt(16, 40, 0, 16, 128, 16, 16, 0)

        pyxel.text(41,43,"x",0)
        pyxel.text(46,43,str(Nb_Grandma_UP),0)
        pyxel.text(40,42,"x",7)
        pyxel.text(45,42,str(Nb_Grandma_UP),7)
        if Cookie_nb >= Grandma_price_UP:
            Large_number(40,50,Grandma_price_UP,11)
        else:
            Large_number(40,50,Grandma_price_UP,8)
        

        if On_Farm_UP == 1:
            pyxel.blt(16, 64, 0, 32, 128, 16, 16, 0)
        else:
            pyxel.blt(16, 64, 0, 16, 128, 16, 16, 0)

        pyxel.text(41,67,"x",0)
        pyxel.text(46,67,str(Nb_Farm_UP),0)
        pyxel.text(40,66,"x",7)
        pyxel.text(45,66,str(Nb_Farm_UP),7)
        if Cookie_nb >= Farm_price_UP:
            Large_number(40,74,Farm_price_UP,11)
        else:
            Large_number(40,74,Farm_price_UP,8)

        if On_Mine_UP == 1:
            pyxel.blt(16, 88, 0, 32, 128, 16, 16, 0)
        else:
            pyxel.blt(16, 88, 0, 16, 128, 16, 16, 0)

        pyxel.text(41,91,"x",0)
        pyxel.text(46,91,str(Nb_Mine_UP),0)
        pyxel.text(40,90,"x",7)
        pyxel.text(45,90,str(Nb_Mine_UP),7)
        if Cookie_nb >= Mine_price_UP:
            Large_number(40,98,Mine_price_UP,11)
        else:
            Large_number(40,98,Mine_price_UP,8)


        if On_Factory_UP == 1:
            pyxel.blt(88, 16, 0, 32, 128, 16, 16, 0)
        else:
            pyxel.blt(88, 16, 0, 16, 128, 16, 16, 0)

        pyxel.text(113,19,"x",0)
        pyxel.text(118,19,str(Nb_Factory_UP),0)
        pyxel.text(112,18,"x",7)
        pyxel.text(117,18,str(Nb_Factory_UP),7)
        if Cookie_nb >= Factory_price_UP:
            Large_number(112,26,Factory_price_UP,11)
        else:
            Large_number(112,26,Factory_price_UP,8)


        if On_Bank_UP == 1:
            pyxel.blt(88, 40, 0, 32, 128, 16, 16, 0)
        else:
            pyxel.blt(88, 40, 0, 16, 128, 16, 16, 0)

        pyxel.text(113,43,"x",0)
        pyxel.text(118,43,str(Nb_Bank_UP),0)
        pyxel.text(112,42,"x",7)
        pyxel.text(117,42,str(Nb_Bank_UP),7)
        if Cookie_nb >= Bank_price_UP:
            Large_number(112,50,Bank_price_UP,11)
        else:
            Large_number(112,50,Bank_price_UP,8)

        if On_Temple_UP == 1:
            pyxel.blt(88, 64, 0, 32, 128, 16, 16, 0)
        else:
            pyxel.blt(88, 64, 0, 16, 128, 16, 16, 0)

        pyxel.text(113,67,"x",0)
        pyxel.text(118,66,str(Nb_Temple_UP),0)
        pyxel.text(112,67,"x",7)
        pyxel.text(117,66,str(Nb_Temple_UP),7)
        if Cookie_nb >= Temple_price_UP:
            Large_number(112,74,Temple_price_UP,11)
        else:
            Large_number(112,74,Temple_price_UP,8)

        if On_Wizard_tower_UP == 1:
            pyxel.blt(88, 88, 0, 32, 128, 16, 16, 0)
        else:
            pyxel.blt(88, 88, 0, 16, 128, 16, 16, 0)

        pyxel.text(113,91,"x",0)
        pyxel.text(118,91,str(Nb_Wizard_UP),0)
        pyxel.text(112,90,"x",7)
        pyxel.text(117,90,str(Nb_Wizard_UP),7)
        if Cookie_nb >= Wizard_tower_price_UP:
            Large_number(112,98,Wizard_tower_price_UP,11)
        else:
            Large_number(112,98,Wizard_tower_price_UP,8)




        #if On_Shipement == 1:
            #pyxel.blt(112, 92, 0, 32, 128, 16, 16, 0)
        #else:
            #pyxel.blt(112, 92, 0, 16, 128, 16, 16, 0)
        #pyxel.text(100,98,str(Shipement),7)

    if On_settings == 1:
        pyxel.blt(0, 0, 0, 64, 128, 16, 16, 5)

    if On_Upgrade_bag == 1 and Setting_menu == 0:
        pyxel.blt(144, 104, 0, 96, 128, 16, 16, 15)

    if On_Upgrade_bag == 2 and Setting_menu == 0:
            pyxel.blt(144, 104, 0, 96, 144, 16, 16, 15)

    if Upgrade_menu == 1 or Upgrade_menu == 2:
        if exposant == True:
            pyxel.text(21,6,str(round(int(Cookie_nb)/(10**exposant_nb),2)),0)
            pyxel.text(37,6,'e',0)
            pyxel.text(41,6,str(exposant_nb),0)
                
            pyxel.text(20,5,str(round(int(Cookie_nb)/(10**exposant_nb),2)),7)
            pyxel.text(36,5,'e',7)
            pyxel.text(40,5,str(exposant_nb),7)
        else:
            pyxel.text(21,6,str(int(Cookie_nb)),0)
            pyxel.text(20,5,str(int(Cookie_nb)),7)

    if  Upgrade_menu == 0 and Setting_menu == 0: #Stats Texts
        pyxel.text(101,31,"CPS :",0) 
        pyxel.text(100,30,"CPS :",7) 
        Large_number(125,30,Total_CPS,7)

        pyxel.text(101,51,"Baked Cookies :",0) 
        pyxel.text(100,50,"Baked Cookies :",7) 
        Large_number(100,58,int(All_time_cookies),7)

        pyxel.text(101,71,"PlayTime : ",0) 
        pyxel.text(100,70,"PlayTime :",7) 
        pyxel.text(101,79,str(int(Hours)),0)
        pyxel.text(116,79,str(int(Minutes)),0)
        pyxel.text(131,79,str(int(Seconds)),0)
        pyxel.text(100,78,str(int(Hours)),7)
        pyxel.text(115,78,str(int(Minutes)),7)
        pyxel.text(130,78,str(int(Seconds)),7)

        pyxel.text(101,89,"Click power :",0) 
        pyxel.text(100,88,"Click power :",7) 
        Large_number(100,96,int(Cookie_per_clic),7)
        if FrameCount > 30:
            pyxel.text(108,79,":",0)
            pyxel.text(124,79,":",0)
            pyxel.text(107,78,":",7)
            pyxel.text(123,78,":",7)

    if Golden_cookie_last > 0:
        if Upgrade_menu == 0 and Setting_menu == 0 :
            if On_Golden_Cookie == 1 :
                pyxel.blt(Golden_cookie_X+1, Golden_cookie_Y+1, 0, 64, 160, 16, 16, 7)
                pyxel.blt(Golden_cookie_X, Golden_cookie_Y, 0, 48, 160, 16, 16, 0)
            else:
                pyxel.blt(Golden_cookie_X+1, Golden_cookie_Y+1, 0, 64, 160, 16, 16, 7)
                pyxel.blt(Golden_cookie_X, Golden_cookie_Y, 0, 32, 160, 16, 16, 0)

    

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
    
    if Golden_cookie_effect_time > 0:
        if Upgrade_menu == 0 and Setting_menu == 0:
            if Golden_cookie_type == 1:
                pyxel.rect(16,0,74,7,1)
                pyxel.rect(17,1,72,5,5)
                pyxel.rect(17,5,72,1,1)
                pyxel.rect(17,1,72,1,12)
                pyxel.rect(17,1,Golden_cookie_effect_time/64,5,10)
                pyxel.rect(17,1,Golden_cookie_effect_time/64,1,7)
                pyxel.rect(17,5,Golden_cookie_effect_time/64,1,9)
                pyxel.rectb(16,0,74,7,2)
                pyxel.text(18,8,"CPS x7",0) 
                pyxel.text(17,7,"CPS x7",10)
            elif Golden_cookie_type == 2:
                pyxel.rect(16,0,74,7,1)
                pyxel.rect(17,1,72,5,5)
                pyxel.rect(17,5,72,1,1)
                pyxel.rect(17,1,72,1,12)
                pyxel.rect(17,1,Golden_cookie_effect_time/10.5,5,10)
                pyxel.rect(17,1,Golden_cookie_effect_time/10.5,1,7)
                pyxel.rect(17,5,Golden_cookie_effect_time/10.5,1,9)
                pyxel.rectb(16,0,74,7,2)
                pyxel.text(18,8,"Click x777",0) 
                pyxel.text(17,7,"Click x777",10) 

    if Setting_menu == 1 and Upgrade_menu == 0:

        pyxel.text(50,37,"Music",7) 
        pyxel.text(50,77,"Sound Effect",7) 







        if Music == 1:
            if On_setting_1 == 1:
                pyxel.blt(104, 32, 0, 0, 176, 16, 16, 12)
            else:
                pyxel.blt(104, 32, 0, 0, 160, 16, 16, 12)
        elif Music == 0:
            if On_setting_1 == 1:
                pyxel.blt(104, 32, 0, 16, 176, 16, 16, 12)
            else:
                pyxel.blt(104, 32, 0, 16, 160, 16, 16, 12)

        if Sound_effect == 1:
            if On_setting_2 == 1:
                pyxel.blt(104, 72, 0, 0, 176, 16, 16, 12)
            else:
                pyxel.blt(104, 72, 0, 0, 160, 16, 16, 12)
        elif Sound_effect == 0:
            if On_setting_2 == 1:
                pyxel.blt(104, 72, 0, 16, 176, 16, 16, 12)
            else:
                pyxel.blt(104, 72, 0, 16, 160, 16, 16, 12)

    if Setting_menu == 0 and Upgrade_menu == 0 and On_Upgrade_arrow == 1:
        pyxel.blt(128, 104, 0, 112, 144, 16, 16, 12)

    if Setting_menu == 0 and Upgrade_menu == 2 and On_Upgrade_arrow == 1:
            pyxel.blt(128, 104, 0, 128, 144, 16, 16, 12)

    if Setting_menu == 1 and Upgrade_menu == 0 and On_save == 1:
        pyxel.blt(24, 96, 0, 16, 192, 16, 16, 12)

    if Setting_menu == 1 and Upgrade_menu == 0 and On_load == 1:
        pyxel.blt(48, 96, 0, 48, 192, 16, 16, 12)
                    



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