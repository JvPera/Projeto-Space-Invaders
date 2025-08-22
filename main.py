from PPlay.window import *
from PPlay.sprite import *
from PPlay.gameimage import *
from game import game_loop
from difficulty import difficulty_loop
from ranking import exibir_ranking
import random

game_title = 'Invaders'

janela = Window(800, 600)
janela.set_title(game_title)

mouse = Window.get_mouse()

button_jogar = Sprite('assets/menu/jogar.png')
button_jogar.set_position(30, 120)

button_dificuldade = Sprite('assets/menu/dificuldade.png')
button_dificuldade.set_position(30, 180)

button_ranking = Sprite('assets/menu/ranking.png')
button_ranking.set_position(30, 240)

button_sair = Sprite('assets/menu/sair.png')
button_sair.set_position(30, 300)

gamespeed = 1

while True:
    if (mouse.is_over_object(button_jogar) and mouse.is_button_pressed(1)):
        game_loop(random.randint(1, 3))

    if (mouse.is_over_object(button_dificuldade) and mouse.is_button_pressed(1)):
        difficulty_loop()

    if (mouse.is_over_object(button_ranking) and mouse.is_button_pressed(1)):
        exibir_ranking()

    if (mouse.is_over_object(button_sair) and mouse.is_button_pressed(1)):
        break

    button_jogar.draw()
    button_dificuldade.draw()
    button_ranking.draw()
    button_sair.draw()
    janela.update()