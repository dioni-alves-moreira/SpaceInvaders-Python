import pygame
import sys
import random

pygame.init()

# -------------TELA---------------------
largura = 1300
altura = 800
tela = pygame.display.set_mode((largura, altura))
pygame.display.set_caption("Space Invaders - Versão 1")
fps = pygame.time.Clock()

# ---------------IMAGEM FUNDO--------------
imgFundo = 'C:/Users/dioni/Downloads/Fundo Estrelado.jpeg'
fundo = pygame.image.load(imgFundo)
fnd_tmn = (largura, altura)
nv_tmn = pygame.transform.scale(fundo, fnd_tmn)

# ------------IMAGEM NAVE--------------
imgNave = 'C:/Users/dioni/Downloads/spaceship.png'
nave = pygame.image.load(imgNave)
tmnNave = (40, 40)
nvTamanho = pygame.transform.scale(nave, tmnNave)

# ----------------IMAGEM ASTEROIDES------------
imgAst = 'C:/Users/dioni/Downloads/asteroid-shape.png'
asteroideimg = pygame.image.load(imgAst)
tamAst = pygame.transform.scale(asteroideimg, (20, 20))
nave_x, nave_y = 630, 700
speed = 7

# ---------IMAGEM LASER--------
imglaser = 'C:/Users/dioni/Downloads/laser.png'
laserimg = pygame.image.load(imglaser)
tiro = pygame.transform.scale(laserimg, (10, 10))

# -------------INTERAÇÕES ASTEROIDES-----------
class Asteroide:
    def __init__(self):
        self.x = random.randint(0, 1280)
        self.y = random.randint(-800, -20)
        self.veloc = random.randint(5, 7)
    def movimento(self):
        self.y += self.veloc
        if self.y > 800:
            self.y = random.randint(-800, -20)
            self.x = random.randint(0, 1280)
            self.veloc = random.randint(5, 7)
    def draw(self, surface):
        surface.blit(tamAst, (self.x, self.y))
    def get_rect(self):
        return pygame.Rect(self.x,self.y, 20, 20)

asteroides = [Asteroide() for _ in range(100)]

# ----------INTERAÇÕES LASER-------------
class Laser:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.speed_laser = -10
    def move(self):
        self.y += self.speed_laser
    def draw(self, surface):
        surface.blit(tiro, (self.x, self.y))
    def get_rect(self):
        return pygame.Rect(self.x, self.y, 10, 10)

lasers = []

# --------LIMITES NAVE-----------
def get_nave_rect():
    return pygame.Rect(nave_x, nave_y, 40, 40)

nave_ativa = True

# --------------INTERAÇÕES TELA---------------
while True:
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
        elif evento.type == pygame.KEYDOWN:
            if evento.key == pygame.K_SPACE and nave_ativa:
                lasers.append(Laser(nave_x + 10, nave_y))
            elif evento.key == pygame.K_RETURN:
                nave_ativa = True
                nave_x, nave_y = 630, 700
                lasers.clear()

    tela.blit(nv_tmn, (0, 0))

    keys  = pygame.key.get_pressed()
    if keys[pygame.K_LEFT] and nave_ativa:
        nave_x -= speed
    if keys[pygame.K_RIGHT] and nave_ativa:
        nave_x += speed
    if keys[pygame.K_UP] and nave_ativa:
        nave_y -= speed
    if keys[pygame.K_DOWN] and nave_ativa:
        nave_y += speed

    if nave_x < 0:
        nave_x = 0
    if nave_x > largura - 40:
        nave_x = largura - 40
    if nave_y < 0:
        nave_y = 0
    if nave_y > altura - 40:
        nave_y = altura - 40

    for asteroide in asteroides:
        asteroide.movimento()
        asteroide.draw(tela)
    
    

    for laser in lasers:
        laser.move()
        laser.draw(tela)

    lasers = [laser for laser in lasers if laser.y > 0]

    for asteroide in asteroides:
        if get_nave_rect().colliderect(asteroide.get_rect()):
            nave_ativa = False
            lasers.clear()
    
    if nave_ativa:
        tela.blit(nvTamanho, (nave_x, nave_y))

    for laser in lasers:
        for asteroide in asteroides:
            if laser.get_rect().colliderect(asteroide.get_rect()):
                lasers.remove(laser)
                asteroides.remove(asteroide)
                break


    pygame.display.flip()
    fps.tick(60)

if __name__ == "__main__":
    game()