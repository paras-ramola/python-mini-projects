# Drawing with Recatngle

# drwaing with pygame.draw(): draw rectangles,circles,lines,pointes,ellipses etc.
#     ->pygame.draw.rect(surface,color,rect)
#     ->pygame.draw.line(surface, color, start_pos, end_pos,width) 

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


while True:
    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            pygame.quit()
            exit()
        if event.type==pygame.MOUSEMOTION:
            if player_rect.collidepoint(event.pos): 
                print('collison')


    screen.blit(sky_surface,(0,0)) 
    screen.blit(ground_surface,(0,300))

    pygame.draw.rect(screen,'red',score_rect)#hex Color
    pygame.draw.rect(screen,'#c0e8ec',score_rect,10)# with width to give a margin
    screen.blit(score_surf,score_rect)

    pygame.draw.line(screen,'Blue',(0,0),(800,600),10)
    pygame.draw.line(screen,'Blue',(0,0),pygame.mouse.get_pos(),10)#this line always follows the mouse

    # pygame.draw.ellipse(screen,'Brown',pygame.Rect(80,30,100,200))



    snail_rect.left -=4
    if(snail_rect.left<0): snail_rect.left=800
    screen.blit(snail_surf,snail_rect)

    screen.blit(player_surf,player_rect)


    pygame.display.update()
    clock.tick(60)
    


