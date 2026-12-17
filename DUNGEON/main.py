import pygame
import sys
import settings
from player import Player
from world import World


pygame.init()

tela = pygame.display.set_mode((
    settings.TELA_LARGURA,
    settings.TELA_ALTURA
))
pygame.display.set_caption(settings.TITULO)

player = Player()
world = World()


clock = pygame.time.Clock()
running = True

paredes = [
    pygame.Rect(200, 150, 200, 30),
    pygame.Rect(100, 300, 30, 180),
    pygame.Rect(450, 250, 200, 30)
] 

player.walls = paredes

while running:
    dt = clock.tick(settings.FPS) / 1000

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    tela.fill((0, 0, 0))

    
    world.draw(tela)

    
    for parede in paredes:
        pygame.draw.rect(tela, (120, 120, 120), parede)
        pygame.draw.rect(tela, (200, 200, 200), parede, 2)

   
    player.move(dt)
    player.update(dt)
    player.draw(tela)

    pygame.display.flip()
   

pygame.quit()
sys.exit()


