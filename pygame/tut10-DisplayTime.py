# pygame.time.ticks()-gives time in milliseconds since pygame.init() was called
# updating score in every frame



import pygame
from sys import exit


def display_score():
     current_time=int(pygame.time.get_ticks()/1000)-start_time
     score_surf=test_font.render(f'Score:{current_time}',False,(64,64,64))
     score_rect=score_surf.get_rect(center=(400,50))
     screen.blit(score_surf,score_rect)


pygame.init() 

screen=pygame.display.set_mode((800,400))
pygame.display.set_caption('Runner')
clock=pygame.time.Clock()

game_active=True #initalizing var
start_time=0

sky_surface=pygame.image.load('graphics/Sky.png').convert_alpha()
ground_surface=pygame.image.load('graphics/ground.png').convert_alpha()

test_font=pygame.font.Font('font/Pixeltype.ttf',50)

# score_surf=test_font.render('My game',False,(64,64,64))#rgb color
# score_rect=score_surf.get_rect(center=(400,50))

snail_surf=pygame.image.load('graphics/snail/snail1.png').convert_alpha()
snail_rect=snail_surf.get_rect(midbottom=(600,300))

player_surf=pygame.image.load('graphics/Player/player_walk_1.png').convert_alpha()
player_rect=player_surf.get_rect(midbottom=(80,300))

player_gravity=0 #By Default


while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            exit()

        if game_active:
            if event.type == pygame.MOUSEBUTTONDOWN:
                if player_rect.collidepoint(event.pos) and player_rect.bottom>=300:
                        player_gravity=-22

            if event.type==pygame.KEYDOWN:
                if event.key==pygame.K_SPACE and player_rect.bottom>=300:
                        player_gravity=-22
        else:
                restart_surf=test_font.render('Restart',False,(64,64,64))#rgb color
                restart_rect=restart_surf.get_rect(center=(400,250))
                screen.blit(restart_surf,restart_rect)

                if event.type==pygame.MOUSEBUTTONDOWN:
                    if event.button==1 : #for left button click
                          if restart_rect.collidepoint(event.pos):
                            snail_rect.left=800
                            game_active=True
                            start_time=int(pygame.time.get_ticks()/1000)#time when we restart



    if game_active:
        screen.blit(sky_surface,(0,0)) 
        screen.blit(ground_surface,(0,300))

        # pygame.draw.rect(screen,'#c0e8ec',score_rect)#hex Color
        # pygame.draw.rect(screen,'#c0e8ec',score_rect,10)
        # screen.blit(score_surf,score_rect)

        display_score()

        snail_rect.left -=8
        if(snail_rect.right<0): snail_rect.left=800
        screen.blit(snail_surf,snail_rect)


        player_gravity += 1 #fall on way down exponentially
        player_rect.y += player_gravity

        if(player_rect.bottom>=300):player_rect.bottom=300
        screen.blit(player_surf,player_rect)

# game_active=False soon as snail touches it
        if snail_rect.colliderect(player_rect):
            game_active=False
    
    # else:
         
        
    pygame.display.update()
    clock.tick(60)
    


