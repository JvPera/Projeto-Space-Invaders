from PPlay.window import *
from PPlay.keyboard import *
from PPlay.gameimage import*
from PPlay.sprite import*
from bullets import ajustar_tiro
from bullets import inimigo_tiro
from enemy import criar_inimigos
from enemy import mover_inimigos
from enemy import morte
from ranking import adicionar_pontuacao
from bullets import*
import random

janela = Window(800, 600)
teclado = Keyboard()
nave = GameImage("nave (1).png")
naveoff = Sprite("naveoff.png", 4)
naveoff.set_total_duration(300)
inimigo = GameImage("inimigo.png")
nave.set_position(janela.width/2 - nave.width/2, janela.height - 1.5*nave.height)
naveoff.set_position(janela.width/2 - nave.width/2, janela.height - 1.5*nave.height)
inimigo.set_position(nave.x, 2*inimigo.height)
tiros = []
disparos = []
inimigos = [[0 for i in range(5)] for j in range(3)]
velx = 300
velt = 400
navetiro_tick = 0
inimigo.tiro_tick = 0
morto_tick = 0

def game_loop(dificuldade):

    if dificuldade == 1:
        L, C = 3, 5
    if dificuldade == 2:
        L, C = 3, 6
    if dificuldade == 3:
        L, C = 4, 6
    LI, CI = L, C

    morto = False
    vazia = False
    rodada = 0

    navetiro_tick = 0
    inimigo.tiro_tick = 0
    morto_tick = 0
    navetiro_delay = dificuldade/2 * 0.5
    inimigo.tiro_delay = 1/dificuldade*0.5 + 1/dificuldade * 0.5
    morto_delay = 2 + janela.delta_time()*15

    inimigos = [[0 for i in range(C)] for j in range(L)]
    criar_inimigos(janela, inimigos, dificuldade, L, C)
    inimigo_invert_tick = 0
    direction = 1


    vidas,vidaspassada = 6+(-dificuldade-1), 6+(-dificuldade-1)
    vidasletra = 'Vidas Restantes:'
    fps = 0
    fpstext = 0
    contador = 0
    pontuação = 0
    pontuaçãoletra = 'Pontuação:'
    fpsletra = 'FPS:'
    rodadaletra = 'RODADA'
    if dificuldade == 1:
        difi = "(Fácil)"
    if dificuldade == 2:
        difi = "(Médio)"
    if dificuldade == 3:
        difi = "(Difícil)"

    #Otimização
    pontox1 = inimigos[0][0].x - inimigo.width
    pontox2 = inimigos[L-1][C-1].x + inimigo.width
    pontoy1 = inimigos[0][0].y - inimigo.height
    pontoy2 = inimigos[L-1][C-1].y + inimigo.height

    while True:
        print(janela.delta_time())
        if (teclado.key_pressed('esc')):
            for p in disparos:
                p.y = janela.height + 100
            for t in tiros:
                t.y = 0 - 100
            return

        #Delays
        navetiro_tick += janela.delta_time()
        inimigo_invert_tick += janela.delta_time()
        inimigo.tiro_tick += janela.delta_time()

        #Inimigos
        if vazia == False:
            mover_inimigos (inimigos,janela,direction, L, C)
            pontox1 += (75 * janela.delta_time()) * direction
            pontox2 += (75 * janela.delta_time()) * direction
            for i in range(L):
                for j in range(C):
                    if inimigos[i][j] != 0:
                        if inimigos[i][j].x < 0 or inimigos[i][j].x > janela.width-inimigos[i][j].width:
                            if inimigo_invert_tick > navetiro_delay:
                                direction = direction * (-1)
                                inimigo_invert_tick = 0
                                for m in range(L):
                                    for v in range(C):
                                        if inimigos[m][v] != 0:
                                            inimigos[m][v].y += 20
                                pontoy1 += 20
                                pontoy2 += 20
                            if inimigos[i][j].y >= nave.y - nave.height - 10:
                                vidas = 0


        #Movimentação do player
        if morto == False:
            if (teclado.key_pressed('right') and nave.x < janela.width - nave.width):
                nave.x = nave.x + (velx * janela.delta_time())
            if (teclado.key_pressed('left') and nave.x > 0):
                nave.x = nave.x - (velx * janela.delta_time())

        #Tiros: player
        if morto == False:
            if teclado.key_pressed('space'):
                if navetiro_tick > navetiro_delay:
                    tiro = Sprite("Player_beam (16 x 16).png")
                    ajustar_tiro(nave, tiro)
                    navetiro_tick = 0
                    tiros.append(tiro)
        for i in tiros:
            i.y = i.y - (velt * janela.delta_time() * 1/dificuldade)
            if i.y < 0:
                tiros.remove(i)

        #Tiros: inimigos
        if vazia == False:
            if inimigo.tiro_tick > inimigo.tiro_delay:
                xx = random.randint(0, L - 1)
                yy = random.randint(0, C - 1)
                if inimigos[xx][yy] != 0:
                    disparo = Sprite("Enemy_projectile (16 x 16).png", 4)
                    disparo.set_total_duration(1000)
                    inimigo_tiro(janela, inimigos, disparo, xx, yy)
                    inimigo.tiro_tick = 0
                    disparos.append(disparo)
            for s in disparos:
                s.y = s.y + (velt * janela.delta_time() * dificuldade*0.2) * (1.01*(rodada+1))
                if s.y > janela.height:
                    disparos.remove(s)

        #Verificação de rodada
        controdada = 0
        for i in range (L):
            for j in range (C):
                if inimigos[i][j] == 0:
                    controdada += 1
        if controdada == L*C:
            vazia = True

        #Rodada
        if vazia == True:
            rodada += 1
            if L < (LI + 3):
                L += 1
            else:
                if C < (CI+1):
                    C += 1
                else:
                    L=L
                    C=C
            inimigos = [[0 for i in range(C)] for j in range(L)]
            criar_inimigos(janela, inimigos, dificuldade, L, C)
            pontox1 = inimigos[0][0].x - 80
            pontox2 = inimigos[L - 1][C - 1].x + 80
            pontoy1 = inimigos[0][0].y - 63
            pontoy2 = inimigos[L - 1][C - 1].y + 63
            for p in disparos:
                p.y = janela.height + 100
            for t in tiros:
                t.y = 0 - 100
            vazia = False

        #FPS
        if fps < 1:
            fps += janela.delta_time()
            contador += 1
        elif fps >= 1:
            fpstext = contador
            contador,fps = 0,0

        #Pontuação
        point = morte (inimigos, janela, tiros, pontuação, L, C, dificuldade, pontox1,
        pontoy1, pontox2, pontoy2)
        pontuação = point

        #Vida
        if vazia == False:
            if morto == False:
                vidas = dano (janela, disparos, nave, vidas)
        if vidas == 0:
            print("Você Morreu!")
            print("Sua pontuação: ", pontuação)
            nome = input("Insira seu nome: ")
            adicionar_pontuacao (nome, pontuação)
            return
        if vidas < vidaspassada:
            morto = True
            vidaspassada -= 1

        #Morte
        if morto == True:
            morto_tick += janela.delta_time()
            nave.set_position(janela.width/2 - nave.width/2, janela.height - 1.5*nave.height)
            if morto_tick >= morto_delay:
                if (teclado.key_pressed('right')) or (teclado.key_pressed('left')):
                    morto = False
                    morto_tick = 0


        #Draw na tela
        janela.set_background_color((0, 0, 0))
        for i in range(L):
            for j in range (C):
                if inimigos[i][j] != 0:
                    inimigos[i][j].draw()
        for j in tiros:
            j.draw()
        for d in disparos:
            d.draw()
            d.update()
        if morto == False:
            nave.draw()
        if morto == True:
            naveoff.draw()
            naveoff.update()
        janela.draw_text(str(fpstext), 60, 10, size=20, color=(255,255,255),
                         font_name="Arial", bold=True, italic=False)
        janela.draw_text(str(fpsletra), 10, 10, size=20, color=(255,255,255),
                         font_name="Arial", bold=True, italic=False)
        janela.draw_text(str(pontuaçãoletra), janela.width - 170, 10, size=20, color=(255,255,255),
                         font_name="Arial", bold=True, italic=False)
        janela.draw_text(str(pontuação), janela.width - 50, 10, size=20, color=(255,255,255),
                         font_name="Arial", bold=True, italic=False)
        janela.draw_text(str(vidas), 180, janela.height - 30, size=20, color=(255,255,255),
                         font_name="Arial", bold=True, italic=False)
        janela.draw_text(str(vidasletra), 10, janela.height - 30, size=20, color=(255,255,255),
                         font_name="Arial", bold=True, italic=False)
        janela.draw_text(str(rodada+1), janela.width/2 + 50, 10, size=20, color=(255,255,255),
                         font_name="Arial", bold=True, italic=False)
        janela.draw_text(str(rodadaletra), janela.width/2 - 50, 10, size=20, color=(255,255,255),
                         font_name="Arial", bold=True, italic=False)
        janela.draw_text(str(difi), janela.width/2 , 35, size=15, color=(255,255,255),
                         font_name="Arial", bold=True, italic=False)
        janela.update()