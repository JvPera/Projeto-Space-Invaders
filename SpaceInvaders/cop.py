from PPlay.window import *
from PPlay.gameimage import *
from PPlay.sprite import *
from PPlay.keyboard import *
import random
from inicio import Menu

janela = Window (1280, 720)
janela.set_title("Star Pixel")
mouse = Window.get_mouse()
teclado = Window.get_keyboard()
cenario = GameImage("ceugame.jpg")
botaoplay = GameImage("botaop.png")
botaodif = GameImage("botaod.png")
botaorank = GameImage("botaornk.png")
botaoexit = GameImage("botaoexit.png")
botaofacil = GameImage("bfacil.png")
botaomedio = GameImage("bmedio.png")
botaodificil = GameImage("bdificil.png")
botaoback = GameImage("botaoback.png")
logo = GameImage("StarPixel.png")


logo.x = janela.width/2 - logo.width/2
logo.y = 50
botaoplay.x = janela.width/3 - botaoplay.width/2
botaoplay.y = janela.height/2
botaodif.x = janela.width - janela.width/3 - botaodif.width/2
botaodif.y = janela.height/2
botaorank.x = janela.width/3 - botaodif.width/2
botaorank.y = janela.height/2 + 150
botaoexit.x = janela.width - janela.width/3 - botaodif.width/2
botaoexit.y = janela.height/2 + 150
botaofacil.x = janela.width/3 - botaofacil.width
botaofacil.y = janela.height/2
botaomedio.x = janela.width/2 - botaomedio.width/2
botaomedio.y = janela.height/2
botaodificil.x = janela.width/2 + botaodificil.width
botaodificil.y = janela.height/2
botaoback.x = janela.width/2 - botaoback.width/2
botaoback.y = janela.height - botaoback.height

menu = True
dificuldades = False
play = False

while True:
    cenario.draw()
    Menu.inicio(janela,mouse,teclado)
    if not(play==True):
        logo.draw()

    if mouse.is_over_object(botaoplay) and mouse.is_button_pressed(1):
        play = True
        menu = False

    if menu == True:
        botaoplay.draw()
        botaodif.draw()
        botaorank.draw()
        botaoexit.draw()
        if mouse.is_over_object(botaoexit) and mouse.is_button_pressed(1):
            janela.close()
        if mouse.is_over_object(botaodif) and mouse.is_button_pressed(1):
            menu = False
            dificuldades = True
    if dificuldades == True:
        botaofacil.draw()
        botaomedio.draw()
        botaodificil.draw()
        botaoback.draw()
        if mouse.is_over_object(botaoback) and mouse.is_button_pressed(1):
            dificuldades = False
            menu = True
    if play == True:
        if teclado.key_pressed("ESC"):
            menu = True
            play = False

    janela.update()