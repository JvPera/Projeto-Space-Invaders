from PPlay.window import *
from PPlay.sprite import *
from PPlay.keyboard import *
import os

RANKING_FILE = "ranking.txt"
janela = Window(800, 600)
mouse = janela.get_mouse()
teclado = Keyboard()

titulo = ("============= Ranking =============")
faixa = ("==+==+==+==+==+==+==+==+==+==+==+==+==+==+==+==+==+==+==+==+==")
vazio = ("Nenhum registro no ranking ainda!")

def adicionar_pontuacao(nome, pontuacao):
    with open(RANKING_FILE, "a") as file:
        file.write(f"{nome},{pontuacao}\n")


def ler_ranking():

    if not os.path.exists(RANKING_FILE):
        return []

    with open(RANKING_FILE, "r") as file:
        linhas = file.readlines()

    rankingt = []
    ranking = []
    for linha in linhas:
        try:
            nome, pontuacao = linha.strip().split(",")
            rankingt.append((nome, int(pontuacao)))
        except ValueError:
            pass

    rankingt.sort(key=lambda x: x[1], reverse=True)
    if len(rankingt) < 5:
        for i in range(len(rankingt)):
            ranking.append(rankingt[i])
    if len(rankingt) >= 5:
        for i in range(5):
            ranking.append(rankingt[i])
    return ranking


def exibir_ranking():
    janela.set_background_color((0, 0, 0))
    while True:
        if (teclado.key_pressed('esc')):
            return
        ranking = ler_ranking()
        janela.draw_text(str(titulo), janela.width/4 - 100, 10, size=30, color=(255,255,255),
                         font_name="Arial", bold=True, italic=False)
        janela.draw_text(str(faixa), janela.width/4 - 200, janela.height - 30, size=30, color=(255,255,255),
                         font_name="Arial", bold=True, italic=False)
        for i, (nome, pontuacao) in enumerate(ranking, start=1):
            janela.draw_text(str(f"{i}. {nome} - {pontuacao}"), janela.width/2 - 70, ((janela.height/4)-20) + 50*i, size=20, color=(255,255,255),
                         font_name="Arial", bold=False, italic=False)
        if not ranking:
            janela.draw_text(str(vazio), janela.width/2 - 200, janela.height/2 - 50, size=25, color=(255, 255, 255),
                             font_name="Arial", bold=False, italic=True)

        janela.update()