from PPlay.window import *
from PPlay.sprite import *
from PPlay.gameimage import *

def criar_inimigos (janela, inimigos, dificuldade, L, C):
    contpos = 0
    for i in range (L):
        for j in range (C):
            inimigo = Sprite("inimigo.png")
            if dificuldade == 1:
                inimigo.x = 0 + (inimigo.width * 1.3) * j
            else:
                inimigo.x = 0 + (inimigo.width*(1 + (dificuldade%4)/10))*j
            inimigo.y = (inimigo.height + (inimigo.height)*i)/1.2
            inimigos[i][j] = inimigo

def mover_inimigos (inimigos,janela,direction, L, C):
    for m in range(L):
        for v in range(C):
            if inimigos[m][v] != 0:
                inimigos[m][v].x += (75*janela.delta_time())*direction

def morte (inimigos, janela, tiros, pontuação, L, C, dificuldade, pontox1,
        pontoy1, pontox2, pontoy2):
    for i in range (L):
        for j in range (C):
            for g in tiros:
                if g.y > pontoy1 and g.y < pontoy2 and g.x > pontox1 and g.x < pontox2:
                    if inimigos[i][j] != 0:
                        if inimigos[i][j].collided(g):
                            tiros.remove(g)
                            inimigos[i][j] = 0
                            pontuação += 10*dificuldade

    return (pontuação)