from PPlay.window import *
from PPlay.sprite import *
import random
def ajustar_tiro(nave, tiro):

    x_fire = nave.x + (nave.width / 2) - (tiro.width / 2) - 1
    y_fire = nave.y  - tiro.height/4

    tiro.x = x_fire
    tiro.y = y_fire

def inimigo_tiro(janela, inimigos, disparo, xx, yy):

    if inimigos[xx][yy] != 0:
        disparo.x = inimigos[xx][yy].x
        disparo.y = inimigos[xx][yy].y + 40

def dano (janela, disparos, nave, vidas):
    for d in disparos:
        if d.collided(nave):
            disparos.remove(d)
            vidas -= 1

    return vidas
