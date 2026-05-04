import pygame
import sys
import os
from pygame.locals import *
import random

pygame.init()
pygame.display.set_caption("JOGO FORCA")

caminho = os.path.dirname(os.path.abspath(__file__))

largura = 1720      
altura = 1080
tela = pygame.display.set_mode((largura, altura), pygame.RESIZABLE)

pygame.mixer.music.load(f"{caminho}\\Song_Faroeste.mp3")
pygame.mixer.music.set_volume(0.3)
pygame.mixer.music.play(-1, 4.0)

# ---------------- CATEGORIAS ----------------
categorias = {
    "comida": [
        "PIZZA", "HAMBURGUER", "LASANHA", "CHOCOLATE",
        "SORVETE", "MACARRAO", "BOLO", "BISCOITO",
        "QUEIJO", "PAO", "ARROZ", "FEIJAO",
        "SALADA", "FRANGO", "CARNE", "LINGUICA",
        "TORTA", "PANQUECA", "BRIGADEIRO", "COXINHA"
    ],

    "objetos": [
        "CADEIRA", "CELULAR", "CANETA", "MOCHILA",
        "COMPUTADOR", "TECLADO", "MOUSE", "LAPIS",
        "BORRACHA", "CADERNO", "GARRAFA", "RELOGIO",
        "OCULOS", "CARTEIRA", "BOLSA", "ESPELHO",
        "TELEVISAO", "VENTILADOR", "NOTEBOOK", "IMPRESSORA"
    ],

    "lugares": [
        "ESCOLA", "PRAIA", "CINEMA", "AEROPORTO",
        "HOSPITAL", "SUPERMERCADO", "RESTAURANTE", "PADARIA",
        "PARQUE", "ESTADIO", "BIBLIOTECA", "IGREJA",
        "SHOPPING", "FARMACIA", "HOTEL", "RODOVIARIA",
        "MUSEU", "TEATRO", "UNIVERSIDADE", "ACADEMIA"
    ]
}

palavra_digitada = ""
estado = "menu"
jogo_iniciado = False
categoria_escolhida = None

# ---------------- FUNÇÕES ----------------
def iniciar_jogo_auto(categoria):
    palavra = random.choice(categorias[categoria])
    return iniciar_base(palavra)

def iniciar_base(palavra):
    lista = list(palavra)

    descobertas = [" " if letra == " " else "_" for letra in palavra]

    usadas = []
    tentativas = 6

    return palavra, lista, descobertas, usadas, tentativas

def processar_letra(letra, lista, descobertas, usadas, tentativas):
    if letra in usadas:
        return descobertas, usadas, tentativas

    usadas.append(letra)

    if letra in lista:
        for i in range(len(lista)):
            if lista[i] == letra:
                descobertas[i] = letra
    else:
        tentativas -= 1

    return descobertas, usadas, tentativas

def verificar_fim(descobertas, tentativas, lista):

    if tentativas <= 0:
        return "perdeu"

    for i in range(len(lista)):
        if lista[i] != " " and descobertas[i] == "_":
            return "jogando"

    return "ganhou"

# ---------------- IMAGEM ----------------
fundo = pygame.image.load(f"{caminho}\\BACKGROUND.jpg")
com = pygame.image.load(f"{caminho}\\Com.jpg")


largura_img = fundo.get_width()
altura_img = fundo.get_height()

escala = min(largura / largura_img, altura / altura_img)

nova_largura = int(largura_img * escala)
nova_altura = int(altura_img * escala)

fundo = pygame.transform.scale(fundo, (nova_largura, nova_altura))
com = pygame.transform.scale(com, (nova_largura, nova_altura))

x_fundo = (largura - nova_largura) // 2
y_fundo = (altura - nova_altura) // 2

centro_x = largura // 2
centro_y = altura // 2

centro_y_texto = y_fundo + nova_altura // 2
centro_manual_x = x_fundo + nova_largura // 4
centro_auto_x = x_fundo + (nova_largura * 3) // 4

fonte_normal = pygame.font.Font(f"{caminho}\\Font_Faroeste.otf", 40)
fonte_hover = pygame.font.Font(f"{caminho}\\Font_Faroeste.otf", 48)
fonte_jogo = pygame.font.Font(f"{caminho}\\Font_Faroeste.otf", 60)

overlay = pygame.Surface((largura, altura))
overlay.fill((0, 0, 0))
overlay.set_alpha(40)

base_rect_manual = pygame.Rect(0, 0, 200, 100)
base_rect_manual.center = (centro_manual_x, centro_y_texto)

base_rect_auto = pygame.Rect(0, 0, 200, 100)
base_rect_auto.center = (centro_auto_x, centro_y_texto)



rect_comida = pygame.Rect(0, 0, 300, 100)
rect_objetos = pygame.Rect(0, 0, 300, 100)
rect_lugares = pygame.Rect(0, 0, 300, 100)

centro_direita_x = int(largura * 0.75 - 30)

rect_comida.center = (centro_direita_x, centro_y - 120)
rect_objetos.center = (centro_direita_x, centro_y)
rect_lugares.center = (centro_direita_x, centro_y + 120)


#IMAGENS:
imagens_forca = [
    pygame.transform.scale(pygame.image.load(f"{caminho}\\Com.jpg"), (nova_largura, nova_altura)),
    pygame.transform.scale(pygame.image.load(f"{caminho}\\1.jpg"), (nova_largura, nova_altura)),
    pygame.transform.scale(pygame.image.load(f"{caminho}\\2.jpg"), (nova_largura, nova_altura)),
    pygame.transform.scale(pygame.image.load(f"{caminho}\\3.jpg"), (nova_largura, nova_altura)),
    pygame.transform.scale(pygame.image.load(f"{caminho}\\4.jpg"), (nova_largura, nova_altura)),
    pygame.transform.scale(pygame.image.load(f"{caminho}\\5.jpg"), (nova_largura, nova_altura)),
    pygame.transform.scale(pygame.image.load(f"{caminho}\\6.jpg"), (nova_largura, nova_altura)),
]

img_manual = [
    pygame.transform.scale(pygame.image.load(f"{caminho}\\1_com.png"), (nova_largura, nova_altura)),
    pygame.transform.scale(pygame.image.load(f"{caminho}\\A.png"), (nova_largura, nova_altura)),
    pygame.transform.scale(pygame.image.load(f"{caminho}\\B.png"), (nova_largura, nova_altura)),
    pygame.transform.scale(pygame.image.load(f"{caminho}\\C.png"), (nova_largura, nova_altura)),
    pygame.transform.scale(pygame.image.load(f"{caminho}\\D.png"), (nova_largura, nova_altura)),
    pygame.transform.scale(pygame.image.load(f"{caminho}\\E.png"), (nova_largura, nova_altura)),
    pygame.transform.scale(pygame.image.load(f"{caminho}\\F.png"), (nova_largura, nova_altura)),
]

# ================= GAME OVER =================
fundo_game_over = pygame.image.load(f"{caminho}\\GAME_OVER.jpg")

largura_go = fundo_game_over.get_width()
altura_go = fundo_game_over.get_height()

escala_go = min(largura / largura_go, altura / altura_go)

nova_largura_go = int(largura_go * escala_go)
nova_altura_go = int(altura_go * escala_go)

fundo_game_over = pygame.transform.scale(fundo_game_over, (nova_largura_go, nova_altura_go))

x_go = (largura - nova_largura_go) // 2
y_go = (altura - nova_altura_go) // 2

som_tocado = False

#-------------- VENCEDOR --------------
fundo_VENCEU = pygame.image.load(f"{caminho}\\YOU_WIN.png")

largura_go_W = fundo_VENCEU.get_width()
altura_go_W = fundo_VENCEU.get_height()

escala_go_W = min(largura / largura_go_W, altura / altura_go_W)

nova_largura_go_W = int(largura_go_W * escala_go_W)
nova_altura_go_W = int(altura_go_W * escala_go_W)

fundo_VENCEU = pygame.transform.scale(fundo_VENCEU, (nova_largura_go_W, nova_altura_go_W))

# --------------- MANUAL --------------
estado = "menu"
palavra_digitada = ""
input_ativo = False

modo = None
# ---------------- LOOP ----------------
jogando = True

while jogando:
    mouse = pygame.mouse.get_pos()

    hover_manual = base_rect_manual.collidepoint(mouse)
    hover_auto = base_rect_auto.collidepoint(mouse)

    texto_modo = fonte_hover.render("Modo", True, (255, 255, 255)) if hover_manual else fonte_normal.render("Modo", True, (255, 255, 255))
    texto_manual = fonte_hover.render("Manual", True, (255, 255, 255)) if hover_manual else fonte_normal.render("Manual", True, (255, 255, 255))

    texto_auto1 = fonte_hover.render("Modo", True, (255, 255, 255)) if hover_auto else fonte_normal.render("Modo", True, (255, 255, 255))
    texto_auto2 = fonte_hover.render("Automático", True, (255, 255, 255)) if hover_auto else fonte_normal.render("Automático", True, (255, 255, 255))

    rect_modo_manual = texto_modo.get_rect(center=(centro_manual_x, centro_y_texto - 30))
    rect_manual = texto_manual.get_rect(center=(centro_manual_x, centro_y_texto + 20))

    rect_modo_auto = texto_auto1.get_rect(center=(centro_auto_x + 30, centro_y_texto - 30))
    rect_auto = texto_auto2.get_rect(center=(centro_auto_x + 30, centro_y_texto + 20))

    # -------- EVENTOS --------
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            jogando = False

        if event.type == KEYDOWN:
            if event.key == K_ESCAPE:
                if estado != "menu":
                    estado = "menu"
                    jogo_iniciado = False
                    pygame.mixer.music.load(f"{caminho}\\Song_Faroeste.mp3")
                    pygame.mixer.music.set_volume(0.3)
                    pygame.mixer.music.play(-1, 4.0)
                else:
                    jogando = False
                    pygame.mixer.music.load(f"{caminho}\\Song_Faroeste.mp3")
                    pygame.mixer.music.set_volume(0.3)
                    pygame.mixer.music.play(-1, 4.0)

            if estado == "auto" and jogo_iniciado and verificar_fim(descobertas, tentativas, lista) == "jogando":
                letra = event.unicode.upper()
                if letra.isalpha():
                    descobertas, usadas, tentativas = processar_letra(
                        letra, lista, descobertas, usadas, tentativas
                    )

            if estado == "palavra" and input_ativo:
                if event.key == K_RETURN:
                    if palavra_digitada != "":
                        palavra_digitada = palavra_digitada.upper()
                        palavra, lista, descobertas, usadas, tentativas = iniciar_base(palavra_digitada)
                        estado = "auto"
                        jogo_iniciado = True

                elif event.key == K_BACKSPACE:
                    palavra_digitada = palavra_digitada[:-1]

                else:
                    if event.unicode.isalpha() or event.unicode == " ":
                        palavra_digitada += event.unicode
            
            

        if event.type == pygame.MOUSEBUTTONDOWN:
            if event.button == 1:

                # MENU → CATEGORIA
                if estado == "menu":
                    if rect_auto.collidepoint(mouse) or rect_modo_auto.collidepoint(mouse):
                        estado = "categoria"

                    elif base_rect_manual.collidepoint(mouse):
                        palavra_digitada = ""
                        input_ativo = True
                        estado = "palavra"
                        modo = "manual"

                    elif base_rect_auto.collidepoint(mouse):
                        estado = "auto"
                        modo = "auto"

                # ESCOLHA DA CATEGORIA
                elif estado == "categoria":
                    if rect_comida.collidepoint(mouse):
                        categoria_escolhida = "comida"
                    elif rect_objetos.collidepoint(mouse):
                        categoria_escolhida = "objetos"
                    elif rect_lugares.collidepoint(mouse):
                        categoria_escolhida = "lugares"

                    if categoria_escolhida:
                        palavra, lista, descobertas, usadas, tentativas = iniciar_jogo_auto(categoria_escolhida)
                        estado = "auto"
                        jogo_iniciado = True

    # -------- DESENHO --------
    tela.fill((0, 0, 0))
    tela.blit(fundo, (x_fundo, y_fundo))
    tela.blit(overlay, (0, 0))

    # MENU
    if estado == "menu":
        som_tocado = False
        tela.blit(texto_modo, rect_modo_manual)
        tela.blit(texto_manual, rect_manual)
        tela.blit(texto_auto1, rect_modo_auto)
        tela.blit(texto_auto2, rect_auto)

    # -------- TELA DE CATEGORIA --------
    if estado == "categoria":
        som_tocado = False
        tela.fill((0, 0, 0))
        tela.blit(com, (x_fundo, y_fundo))
        tela.blit(overlay, (0, 0))

        # HOVER DETECÇÃO
        hover_comida = rect_comida.collidepoint(mouse)
        hover_objetos = rect_objetos.collidepoint(mouse)
        hover_lugares = rect_lugares.collidepoint(mouse)

        # TEXTO COM HOVER
        txt1 = fonte_hover.render("Comida", True, (255,255,255)) if hover_comida else fonte_normal.render("Comida", True, (255,255,255))
        txt2 = fonte_hover.render("Objetos", True, (255,255,255)) if hover_objetos else fonte_normal.render("Objetos", True, (255,255,255))
        txt3 = fonte_hover.render("Lugares", True, (255,255,255)) if hover_lugares else fonte_normal.render("Lugares", True, (255,255,255))

        tela.blit(txt1, txt1.get_rect(center=rect_comida.center))
        tela.blit(txt2, txt2.get_rect(center=rect_objetos.center))
        tela.blit(txt3, txt3.get_rect(center=rect_lugares.center))


    # -------- MODO AUTOMÁTICO --------
    centro_direita_x = x_fundo + int(nova_largura * 0.725)

    

    if estado == "auto" and jogo_iniciado:
        som_tocado = False

        tela.fill((0, 0, 0))
        erros_atuais = min(6, 6 - tentativas)
        if modo == "manual":
            tela.blit(img_manual[erros_atuais], (x_fundo, y_fundo))
        elif modo == "categoria" or estado == "auto":
            tela.blit(imagens_forca[erros_atuais], (x_fundo, y_fundo))
        tela.blit(overlay, (0, 0))

        palavra_txt = " ".join(descobertas)
        usadas_txt = " ".join(usadas)

        render1 = fonte_jogo.render(palavra_txt, True, (255, 255, 255))
        render2 = fonte_normal.render(usadas_txt, True, (200, 200, 200))

        tela.blit(render1, render1.get_rect(center=(centro_direita_x, centro_y - 100)))
        tela.blit(render2, render2.get_rect(center=(centro_direita_x, centro_y + 100)))

        resultado = verificar_fim(descobertas, tentativas, lista)
        if resultado == "perdeu":
            estado = "game_over"
        elif resultado == "ganhou":
            estado = "venceu"
         

    # ---------------- MODO MANUAL ---------------
    if estado == "palavra":
        som_tocado = False

        tela.fill((0, 0, 0))
        tela.blit(img_manual[0], (x_fundo, y_fundo))
        tela.blit(overlay, (0, 0))

        # Mostra * no lugar das letras
        oculto = "*" * len(palavra_digitada)

        texto_input = fonte_jogo.render(oculto, True, (255,255,255))
        texto_instrucao = fonte_normal.render("Digite a palavra", True, (200,200,200))

        tela.blit(texto_input, texto_input.get_rect(center=(centro_direita_x, centro_y)))
        tela.blit(texto_instrucao, texto_instrucao.get_rect(center=(centro_direita_x, centro_y + 100)))


    # ================= GAME OVER =================
    elif estado == "game_over":
        tela.blit(fundo_game_over, (x_go, y_go))

        if not som_tocado:
            pygame.mixer.music.stop()  # para música atual

            pygame.mixer.music.load(f"{caminho}\\GAME_OVER_SOM.mp3")
            pygame.mixer.music.play(0, 7.0)  # começa no segundo 7

            som_tocado = True

    elif estado == "venceu":
        tela.blit(fundo_VENCEU, (x_go, y_go))

        if not som_tocado:
            pygame.mixer.music.stop()  # para música atual
            
            pygame.mixer.music.load(f"{caminho}\\Victory.mp3")
            pygame.mixer.music.play(0, 1.0)  # começa no segundo 7

            som_tocado = True



    pygame.display.flip()

pygame.quit()