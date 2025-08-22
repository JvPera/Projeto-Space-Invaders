from PPlay.window import *
from PPlay.sprite import *
from PPlay.keyboard import *
from game import game_loop

janela = Window(800, 600)
mouse = janela.get_mouse()
teclado = Keyboard()

button_facil = Sprite('assets/difficulty/facil.png')
button_facil.set_position(30, 160)

button_medio = Sprite('assets/difficulty/medio.png')
button_medio.set_position(30, 220)

button_dificil = Sprite('assets/difficulty/dificil.png')
button_dificil.set_position(30, 280)


def difficulty_loop():
    janela.set_background_color((0, 0, 0))
    
    while True:

        if (mouse.is_over_object(button_facil) and mouse.is_button_pressed(1)):
            return game_loop(1)
        
        if (mouse.is_over_object(button_medio) and mouse.is_button_pressed(1)):
            return game_loop(2)
        
        if (mouse.is_over_object(button_dificil) and mouse.is_button_pressed(1)):

            return game_loop(3)

        button_facil.draw()
        button_medio.draw()
        button_dificil.draw()
        janela.update()


