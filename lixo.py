from PPlay.window import *
from PPlay.gameimage import *
from PPlay.sprite import *
from PPlay.keyboard import *
import random

janela = Window(1024, 683)
janela.set_title("PongBol")
cenario = GameImage("campopixel (2).jpeg")
bola = Sprite("bola (1).png", 4)
bola.set_total_duration(600)
gol1 = Sprite("goleiro (6).png")
gol2 = GameImage("goleiro (7).png")

gol1.x = janela.width - gol1.width
gol1.y = janela.height/2 - gol2.height/2

gol2.x = 0
gol2.y = janela.height/2 - gol2.height/2

bola.x = janela.width/2 - bola.width/2
bola.y = janela.height/2 - bola.height/2

pontogol1 = 0
pg1 = 0
pontogol2 = 0
pg2 = 0
barra = '-'
bar = '-'

velx = 2
vely = 2

play = False

teclado = Window.get_keyboard()

ale = random.randint(0,1)
ato = random.randint(2,3)

while True:
    if bola.x < 0 - bola.width or bola.x > janela.width + bola.width:
        if bola.x < 0:
            pontogol2 += 1
            pg2 += 1
        else:
            pontogol1 += 1
            pg1 += 1
        bola.x = janela.width / 2 - bola.width / 2
        bola.y = janela.height / 2 - bola.height / 2
        gol1.x = janela.width - gol1.width
        gol1.y = janela.height / 2 - gol1.height / 2
        gol2.x = 0
        gol2.y = janela.height / 2 - gol2.height / 2
        velx = 2
        vely = 2
        ale = random.randint(0, 1)
        ato = random.randint(2, 3)
        play = False

    if teclado.key_pressed("space"):
        play = True

    if play:

        if teclado.key_pressed("up") and gol1.y > 0:
            gol1.y -= 2
        if teclado.key_pressed("down") and gol1.y < janela.height - gol1.height:
            gol1.y += 2


# colisão da bola
        if bola.y<0 or bola.y> janela.height - bola.height :
            vely = -vely
        if bola.collided(gol1) or bola.collided(gol2):
            if velx <= 2.75:
                velx = velx * -1.15

            else:
                velx *= -1

# movimentação da ia
        if ale == 1:
            bola.x += velx
        elif ale == 0:
            bola.x -= velx

        if ato == 2:
            bola.y += vely
            if bola.x <= janela.width / 2 + 100 or vely < 0:
                if bola.y < gol2.y and gol2.y > 0:
                    gol2.y -= 1.9
                if bola.y > gol2.y and gol2.y < janela.height - gol2.height:
                    gol2.y += 1.9

        elif ato == 3:
            bola.y -= vely
            if bola.x <= janela.width / 2 + 100 or vely < 0:
                if bola.y < gol2.y and gol2.y > 0:
                    gol2.y -= 1.9
                if bola.y > gol2.y and gol2.y < janela.height - gol2.height:
                    gol2.y += 1.9

    cenario.draw()
    bola.draw()
    janela.draw_text(str(pg1), (1.5 * janela.width / 8) + 2 , 3 * janela.height / 4 - 3, size=120,
                     font_name="Arial", bold=True, italic=False)
    janela.draw_text(str(pg2), 6 * janela.width / 8 -8, 3 * janela.height / 4 - 3, size=120,
                     font_name="Arial", bold= True, italic=False)
    janela.draw_text(str(bar), janela.width / 2 - 14 - 8, 3 * janela.height / 4 - 7, size=115,
                     font_name="Arial", bold=True, italic=False)
    janela.draw_text(str(pontogol1), (1.5*janela.width/8) + 10, 3*janela.height/4, size=110, color=(255,255,255),
                 font_name="Arial", bold=False, italic=False)
    janela.draw_text(str(pontogol2), 6*janela.width/8, 3*janela.height/4, size=110,  color=(255,255,255),
                 font_name="Arial", bold=False, italic=False)
    janela.draw_text(str(barra), janela.width/2 - 14 , 3* janela.height / 4, size=100,  color=(255,255,255),
                 font_name="Arial", bold=False, italic=False)
    gol1.draw()
    gol2.draw()
    bola.update()
    janela.update()