import pygame
exit()


running = True
screenWidth = 1280
screenHeight = 720


#monta a tela
screen = pygame.display.set_mode((screenWidth, screenHeight))
pygame.display.set_caption('Nome_janela')
clock = pygame.time.Clock()
wallpaper = pygame.image.load("ratshaker/img/wallpaper.jpg")


width = 25
height = 25
aq = [[[None] * width] * height]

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
