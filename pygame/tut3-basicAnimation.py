#Note: 1.our screen(image/background) is continously updating 60 fps ,but we can't see it because it is in same position
# 2. .convert() and .convert_alpha ()  improves rendering speed by converting the image to the same pixel format as the display.-smooth display
#.convert()- for images without transparency (e.g., JPEGs).
# convert_alpha() -for images with transparency (e.g., PNGs with alpha channels).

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

snail_surface=pygame.image.load('pygame/graphics/snail/snail1.png').convert_alpha()
snail_x_pos=600

while True:
    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            pygame.quit()
            exit()
    

    screen.blit(sky_surface,(0,0)) 
    screen.blit(ground_surface,(0,300))
    screen.blit(text_surface,(300,50))

    snail_x_pos -=4 #snail will move to left
    if(snail_x_pos<0): snail_x_pos=600
    
    screen.blit(snail_surface,(snail_x_pos,290))

    pygame.display.update()
    clock.tick(60)
    
