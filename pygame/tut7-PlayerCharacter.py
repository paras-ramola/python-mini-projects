# The Player Character
# 1.keyboard input:pygame.key,event loop
#       ->pygame.key.get_pressed: get the state of all keyboard buttons
# Some of keys button
# pygame
# Constant         Description
# ---------------------------------
# K_BACKSPACE      backspace
# K_TAB            tab
# K_CLEAR          clear
# K_RETURN         return
# K_PAUSE          pause
# K_ESCAPE         escape
# K_SPACE          space


# 2.jump+gravity+fall(tut-8)
# 3.floor



import pygame
from sys import exit

pygame.init() 

screen=pygame.display.set_mode((800,400))
pygame.display.set_caption('Runner')
clock=pygame.time.Clock()

sky_surface=pygame.image.load('pygame/graphics/Sky.png').convert_alpha()
ground_surface=pygame.image.load('pygame/graphics/ground.png').convert_alpha()

test_font=pygame.font.Font('pygame/font/Pixeltype.ttf',50)

score_surf=test_font.render('My game',False,(64,64,64))#rgb color
score_rect=score_surf.get_rect(center=(400,50))

snail_surf=pygame.image.load('pygame/graphics/snail/snail1.png').convert_alpha()
snail_rect=snail_surf.get_rect(midleft=(600,300))

player_surf=pygame.image.load('pygame/graphics/Player/player_walk_1.png').convert_alpha()
player_rect=player_surf.get_rect(midbottom=(80,300))

player_gravity=0 #By Default


while True:
    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            pygame.quit()
            exit()


# Check if space is pressed using event loop
        if event.type==pygame.KEYDOWN:# check if any button is pressed
            if event.key==pygame.K_SPACE:# check if 'space' is pressed
                print('Jump')

        if event.type==pygame.KEYUP:
                print('Key Up')


    screen.blit(sky_surface,(0,0)) 
    screen.blit(ground_surface,(0,300))

    pygame.draw.rect(screen,'#c0e8ec',score_rect)#hex Color
    pygame.draw.rect(screen,'#c0e8ec',score_rect,10)
    screen.blit(score_surf,score_rect)

    snail_rect.left -=4
    if(snail_rect.right<0): snail_rect.left=800
    screen.blit(snail_surf,snail_rect)

# Check if space is pressed using pygame.key
    # keys=pygame.key.get_pressed()
    # if keys[pygame.K_SPACE]:#
    #         print('Jump')

    pygame.display.update()
    clock.tick(60)
    


