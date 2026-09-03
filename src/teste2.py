# import pygame
import random
from sys import exit
# exit()


# pygame.init()
running = True
width = 1280
height = 720

#monta a tela
screen = pygame.display.set_mode((width, height))
pygame.display.set_caption('Nome_janela')
clock = pygame.time.Clock()
wallpaper = pygame.image.load("ratshaker/img/wallpaper.jpg")

valores = []

while True:
    #get all evenets in game
    for event in pygame.event.get():
        #fecha o jogo se parar
        if event.type == pygame.QUIT:
            running = False
            pygame.quit()
            exit()

    if running:
        print("yes")
        screen.fill("red")
        screen.blit(wallpaper, (0,0))

    pygame.display.update()
    dt = clock.tick(60) / 1000
