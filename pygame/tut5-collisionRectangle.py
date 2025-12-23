# Collison with Rectangle


#1. rect1.colliderect(rect2)-> 1:if rect1 &rect2 are colliding else 0
# triggers multiple collison because multiple frame where two rect are colliding

#2. rect1.collidepoint(x,y)-> 1:if a point is inside a rectangle

# 3.getting a mouse position
# (i) pygame.mouse,
#   ->pygame.mouse.get_pos(): gives mouse position
#   ->pygame.mouse.get_pressed():return three bool value for Left mouse button, Middle mouse button, Right mouse button
# (ii)event loop
#   ->event.type==pygame.MOUSEMOTION: gives x,y position of mouse
#   ->event.type==pygame.MOUSEBUTTONUP: mouse is released
#   ->event.type==pygame.MOUSEBUTTONDOWN: mouse is pressed




import pygame
from sys import exit

pygame.init() 

screen=pygame.display.set_mode((700,500))
pygame.display.set_caption('Runner')
clock=pygame.time.Clock()

sky_surface=pygame.image.load('pygame/graphics/Sky.png').convert_alpha()
ground_surface=pygame.image.load('pygame/graphics/ground.png').convert_alpha()

test_font=pygame.font.Font('pygame/font/Pixeltype.ttf',50)
text_surface=test_font.render('My game',False,'Black')

snail_surf=pygame.image.load('pygame/graphics/snail/snail1.png').convert_alpha()
snail_rect=snail_surf.get_rect(midleft=(600,300))

player_surf=pygame.image.load('pygame/graphics/Player/player_walk_1.png').convert_alpha()
player_rect=player_surf.get_rect(midbottom=(80,300))


while True:
    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            pygame.quit()
            exit()
# gives mouse position when mouse is moved
        if event.type==pygame.MOUSEMOTION:
            # print(event.pos)
            if player_rect.collidepoint(event.pos):            # check if mouse is over player_rect
                print('collison')


        


    

    screen.blit(sky_surface,(0,0)) 
    screen.blit(ground_surface,(0,300))
    screen.blit(text_surface,(300,50))


    snail_rect.left -=4
    if(snail_rect.left<0): snail_rect.left=600
    screen.blit(snail_surf,snail_rect)

    screen.blit(player_surf,player_rect)

# if player_rect collide with snail_rect
#     if player_rect.colliderect(snail_rect):print('Collison')

    mouse_pos=pygame.mouse.get_pos() # getting mouse pos
    # if mouse pointer  collide with player_rect print
    # if player_rect.collidepoint(mouse_pos):
    #     print(pygame.mouse.get_pressed())

    pygame.display.update()
    clock.tick(60)
    


