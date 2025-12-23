import pygame
import sys

pygame.init()

largura = 1300
altura = 800
tela = pygame.display.set_mode((largura, altura))
pygame.display.set_caption("Space Invaders - Versão 2")
fps = pygame.time.Clock()
#--------------------------------------------------

fontePrincipal = pygame.font.SysFont("Verdana", 100)
texto = "SPACE INVADERS"
tcolor = 
exibicao = fontePrincipal.render(texto, True, ())
texto_x = (largura - exibicao.get_width()) // 2
posicao = (texto_x, 250)
# -------------------------------------------------

fonteSecundaria = pygame.font.SysFont("Verdana", 30)
texto2 = "NÍVEL DE DIFICULDADE"
exibir = fonteSecundaria.render(texto2, True, (255, 255, 255))
posicaox = (largura - exibir.get_width()) // 2
t2 = (posicaox, 400)

while True:
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
    
    tela.blit(exibicao, posicao)
    tela.blit(exibir, t2)

    pygame.display.flip()
    fps.tick(60)