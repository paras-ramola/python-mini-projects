# A Surface transform is an operation that moves or resizes the pixels. All these functions take a Surface to operate on and return a new Surface with the results.

# 1.pygame.transform.scale(): resize to new resolution
# scale(surface, size, dest_surface=None)
# 2.pygame.transform.rotozoom(): filtered scale and rotation
# rotozoom(surface, angle, scale) -> Surface
# 3.pygame.transform.scale2x():2x image
# scale2x(surface, dest_surface=None) -> Surface


import pygame
from sys import exit

def display_score():
     current_time=int(pygame.time.get_ticks()/1000)-start_time
     score_surf=test_font.render(f'Score:{current_time}',False,(64,64,64))
     score_rect=score_surf.get_rect(center=(400,50))
     screen.blit(score_surf,score_rect)
     return current_time


pygame.init() 

screen=pygame.display.set_mode((800,400))
pygame.display.set_caption('Runner')
clock=pygame.time.Clock()

game_active=False #initalizing var
start_time=0
score=0

sky_surface=pygame.image.load('graphics/Sky.png').convert_alpha()
ground_surface=pygame.image.load('graphics/ground.png').convert_alpha()

test_font=pygame.font.Font('font/Pixeltype.ttf',50)

snail_surf=pygame.image.load('graphics/snail/snail1.png').convert_alpha()
snail_rect=snail_surf.get_rect(midbottom=(600,300))

player_surf=pygame.image.load('graphics/Player/player_walk_1.png').convert_alpha()
player_rect=player_surf.get_rect(midbottom=(80,300))

# intro screen
player_gravity=0 #By Default
player_stand=pygame.image.load('graphics/Player/player_stand.png').convert_alpha()
# player_stand=pygame.transform.scale(player_stand,(200,400))
# player_stand=pygame.transform.scale2x(player_stand)
player_stand=pygame.transform.rotozoom(player_stand,0,2)
player_stand_rect=player_stand.get_rect(center=(400,200))

title=test_font.render('Bhagam Bhag',False,(85, 171, 45))
title_rect=title.get_rect(center=(400,50))

game_msg=test_font.render('Press space to run',False,(85, 171, 45))
game_msg_rect=game_msg.get_rect(center=(400,320))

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
            if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
                game_active = True
                snail_rect.left=800
                start_time = int(pygame.time.get_ticks() / 1000)



    if game_active:
        screen.blit(sky_surface,(0,0)) 
        screen.blit(ground_surface,(0,300))

        score=display_score()

        snail_rect.left -=8
        if(snail_rect.right<0): snail_rect.left=800
        screen.blit(snail_surf,snail_rect)


        player_gravity += 1 #fall on way down exponentially
        player_rect.y += player_gravity

        if(player_rect.bottom>=300):player_rect.bottom=300
        screen.blit(player_surf,player_rect)

        if snail_rect.colliderect(player_rect):
            game_active=False
    
    else:
         screen.fill((94,129,162))
         screen.blit(player_stand,player_stand_rect)
         screen.blit(title,title_rect)
         

         score_msg=test_font.render(f'Score:{score}',False,(85, 171, 45))
         score_msg_rect=score_msg.get_rect(center=(400,320))

         if score==0:#at start: only msg
            screen.blit(game_msg,game_msg_rect)
         else:
            screen.blit(score_msg,score_msg_rect)
         
        
    pygame.display.update()
    clock.tick(60)
    


