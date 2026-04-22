import pygame
import sys
import os

pygame.init() # Para o arquivo pygame iniciar
pygame.display.set_caption("BATALHA NAVAL") # Onde definimos o nome da janela

#Caminho
caminho = os.path.dirname(os.path.abspath(__file__)) # Define o caminho dos elementos do jogo, todos na pasta do próprio arquivo

#Som Background
pygame.mixer.music.load(f"{caminho}\\Song_background.mp3")
pygame.mixer.music.set_volume(0.3)
pygame.mixer.music.play(-1)


qtd_coluna = 8
qtd_linha = 6
OFFSET = 40

# Tela
largura = 80 * qtd_coluna + OFFSET + 20
altura = 80 * qtd_linha + 150
tela = pygame.display.set_mode((largura, altura))
fonte = pygame.font.Font(f"{caminho}\\PressStart2P.ttf", 20)