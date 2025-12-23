import pygame
from sys import exit

pygame.init() #to initialize all imported PyGame modules

width=400
heigth=300
screen=pygame.display.set_mode((width,heigth)) #Display Surface
pygame.display.set_caption('Runner') #set title

clock=pygame.time.Clock() #makes a clock object that can be used to keep track of time

while True:
    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            pygame.quit()
            exit()
    #draw all our element inside while loop
    #update everything inside while loop
    pygame.display.update()
    clock.tick(60) #while loop shoul not run faster than 60 frame per sec