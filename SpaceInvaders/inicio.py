import constantes
from constantes import*

#Função Menu:
def Menu (janela,mouse,teclado):

    #Variáveis condicionais:
    menu = True
    dificuldades = False
    play = False

    while True:
        constantes.cenario.draw()

        #Quando estiver na tela inicial do menu:
        if menu == True:
            constantes.logo.draw()
            constantes.botaoplay.draw()
            constantes.botaodif.draw()
            constantes.botaorank.draw()
            constantes.botaoexit.draw()
            if mouse.is_over_object(botaoexit) and mouse.is_button_pressed(1):
                janela.close()
            if mouse.is_over_object(botaoplay) and mouse.is_button_pressed(1):
                play = True
                menu = False
            if mouse.is_over_object(botaodif) and mouse.is_button_pressed(1):
                menu = False
                dificuldades = True

        #Quando estiver na tela de dificuldades:
        if dificuldades == True:
            constantes.logo.draw()
            constantes.botaofacil.draw()
            constantes.botaomedio.draw()
            constantes.botaodificil.draw()
            constantes.botaoback.draw()
            if mouse.is_over_object(botaoback) and mouse.is_button_pressed(1):
                dificuldades = False
                menu = True

        #Quando estiver no gameloop vazio:
        if play == True:
            if teclado.key_pressed("ESC"):
                menu = True
                play = False

        janela.update()