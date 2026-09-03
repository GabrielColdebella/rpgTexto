import pygame
import random
from sys import exit
# exit()

def display_score():
    current_time = pygame.time.get_ticks()
    score_surface = test_font.render(f"{current_time//1000 - startTime}", False, (64,64,64))
    score_rect = score_surface.get_rect(center = (width/2, 150))
    screen.blit(score_surface, score_rect)

pygame.init()
running = False
width = 1280
height = 720
startTime = 0

#monta a tela
screen = pygame.display.set_mode((width, height))
pygame.display.set_caption('Nome_janela')
clock = pygame.time.Clock()

#monta o plano de fundo
wallpaper = pygame.image.load("ratshaker/img/wallpaper.jpg")

#rat
rat_gravity = 0
rat = pygame.transform.scale(pygame.image.load("ratshaker/img/Rat.png").convert_alpha(), (150,150))
rat_rectangle = rat.get_rect(topleft = (50,height/2))

#mmonta o rato-eira
ratoeira = pygame.transform.scale(pygame.image.load("ratshaker/img/ratoeira.png").convert_alpha(), (140,100))
ratoeira_rectangle = ratoeira.get_rect(center = (width + 10, random.randint(50, height-50)))

#monta queijo
cheese = pygame.transform.scale(pygame.image.load("ratshaker/img/cheese.png").convert_alpha(), (140,100))
cheese_rectangle = cheese.get_rect(center = (width + 10, random.randint(50, height-50)))

#monta o placar
test_font = pygame.font.Font(None, 50)
game_name = test_font.render("Rato louco 2007", False, (111, 196, 169))
game_name_rect = game_name.get_rect(center = (400,130))

while True:
    #get all evenets in game
    for event in pygame.event.get():
        #fecha o jogo se parar
        if event.type == pygame.QUIT:
            running = False
            pygame.quit()
            exit()
            
        if running:
            #comandos
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE:
                    rat_gravity -= 15

            # if event.type == pygame.KEYUP:
        else:
            if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
                running = True
                ratoeira_rectangle.left = width + 20
                startTime = pygame.time.get_ticks()//1000

    if running:
        #plano de fundo e texto
        screen.blit(wallpaper, (0,0))

        #ratoeira
        ratoeira_rectangle.left -= 10
        if ratoeira_rectangle.left < -100: 
            ratoeira_rectangle.y = random.randint(1, height-1)
            ratoeira_rectangle.left = width
        screen.blit(ratoeira, ratoeira_rectangle)

        #cheese
        cheese_rectangle.left -= 10
        if cheese_rectangle.left < -100: 
            cheese_rectangle.y = random.randint(1, height-1)
            cheese_rectangle.left = width
        screen.blit(cheese, cheese_rectangle)

        #rato
        rat_gravity += 0.3
        rat_rectangle.bottom += rat_gravity
        screen.blit(rat, rat_rectangle)

        mouse_pos = pygame.mouse.get_pos()
        if rat_rectangle.collidepoint(mouse_pos):
            print(pygame.mouse.get_pressed())
        if ratoeira_rectangle.colliderect(rat_rectangle):
            screen.blit(pygame.image.load("ratshaker/img/explosion.gif"), ratoeira_rectangle)
    
        if rat_gravity >= 15:
            rat_gravity = 15
        elif rat_gravity >= 40:
            rat_gravity = 40

        if rat_rectangle.top <= 0:
            rat_rectangle.top = 0
            rat_gravity = 0.9
        elif rat_rectangle.bottom >= height:
            rat_rectangle.bottom = height
            rat_gravity = 0

        if cheese_rectangle.colliderect(rat_rectangle):
            startTime -= 10
        #colisao
        if ratoeira_rectangle.colliderect(rat_rectangle):
            running = False

        display_score()
    else:
        screen.fill((94,129,162))
        screen.blit(game_name, game_name_rect)
        screen.blit(pygame.transform.scale(pygame.image.load("ratshaker/img/rat_jump.png").convert_alpha(), (500,500)), (width/4, height/4))

    pygame.display.update()
    dt = clock.tick(60) / 1000

