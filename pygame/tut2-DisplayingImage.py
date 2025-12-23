# Note:Surface
# (i) Display surface-> The game window. Anything displayed goes on here
# Syntax: 'pygame.display.set_mode()'
# Must be unique.
# It is always visible
# (ii) (regular) surface-> Essentially a single image (something imported, rendered text or a plain color)
# Needs to be put on display surface to be visible
# Syntax: 'pygame.Surface.blit()'
#flexible amount
#only displayed when connectes to display surface



import pygame
from sys import exit

pygame.init() 

screen=pygame.display.set_mode((700,500))#display surface
pygame.display.set_caption('Runner')
clock=pygame.time.Clock()

#1.Regular Surface with Color
# surface_1=pygame.Surface((100,200))# regular surface
# surface_1.fill('Red')

#2.Regular Surface with Image
#loading a image in a display surface
sky_surface=pygame.image.load('pygame/graphics/Sky.png')

#loading an image onto a image
ground_surface=pygame.image.load('pygame/graphics/ground.png')


#3.Regular Surface with Text
#(i) creating a font style-> pygame.font.Font(font type,font size)
test_font=pygame.font.Font('pygame/font/Pixeltype.ttf',50)
#(ii)Write text on a surface-> test_font.render(text,anti-aliase,color)
text_surface=test_font.render('My game',False,'Black')




while True:
    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            pygame.quit()
            exit()
    
    #screen.blit(regular_surface,(x,y))
    #place an image onto the screens of pygame applications.

    screen.blit(sky_surface,(0,0)) 
    screen.blit(ground_surface,(0,300))
    screen.blit(text_surface,(300,50))

    pygame.display.update()
    clock.tick(60)
    