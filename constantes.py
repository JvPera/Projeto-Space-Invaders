from PPlay.window import *
from PPlay.gameimage import GameImage

#Definições básicas:
janela = Window (1280, 720)
mouse = Window.get_mouse()
teclado = Window.get_keyboard()
janela.set_title("Star Pixel")

#GameImages:
cenario = GameImage("ceugame.jpg")
logo = GameImage("StarPixel.png")
#GameImages dos botões:
botaoplay = GameImage("botaop.png")
botaodif = GameImage("botaod.png")
botaorank = GameImage("botaornk.png")
botaoexit = GameImage("botaoexit.png")
botaofacil = GameImage("bfacil.png")
botaomedio = GameImage("bmedio.png")
botaodificil = GameImage("bdificil.png")
botaoback = GameImage("botaoback.png")


#Posição dos elementos visuais:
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