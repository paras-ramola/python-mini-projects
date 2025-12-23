

#image information->surface
#placement info->rectangle

# position of rectangle->x,y
# top, left, bottom, right
# topleft, bottomleft, topright, bottomright
# midtop, midleft, midbottom, midright
# center, centerx, centery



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
#create a rectangle
# (i) snail_rect=pygame.Rect(left,top,width,height)
# (ii) draws rect around a surface
snail_rect=snail_surf.get_rect(midleft=(600,300))

player_surf=pygame.image.load('pygame/graphics/Player/player_walk_1.png').convert_alpha()
player_rect=player_surf.get_rect(midbottom=(80,300))


while True:
    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            pygame.quit()
            exit()
    

    screen.blit(sky_surface,(0,0)) 
    screen.blit(ground_surface,(0,300))
    screen.blit(text_surface,(300,50))

# to move the surface inside rect move rect
    snail_rect.left -=4
    if(snail_rect.left<0): snail_rect.left=600
#placing the surface in rect
    screen.blit(snail_surf,snail_rect)



    screen.blit(player_surf,player_rect)

    pygame.display.update()
    clock.tick(60)
    


