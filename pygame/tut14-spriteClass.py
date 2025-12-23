# 1.Sprite Class: A class that contains a surface and a rectangle; it can be drawn and updated very easily
# (i) Syntax: class cls_name(pygame.sprite.Sprite)
# (ii) the class take two arguments:    
#   (a). Image:self.image, 
#   (b). Rectangle: self.rect
# (iii) Pygame doesn't draw sprite automatically, we can't also use screen.blit() in sprite
# (iv) Drawing Sprite:
#   (a). Create Sprite,
#   (b). place sprite in Group or     Group Single,
#   (c). draw/update all sprite in that group: 'player.draw(surface)' and  'player.update()'
# (v). types of Group:
#   (a) Group: A group for multiple sprites(flies and snails)
#   (b) GroupSingle: A group with a single sprite(player)
# Note we made two diff. group for obstacle and player to check collisions
# (vi) adding sprite collisons:
# Syntax: spritecollide(sprite,group,dokill): return a list of collided sprites,dokill is a bool ,if it is true it delete the snail when it thouches player



          
     

import pygame
from sys import exit
from random import randint, choice

# 1.Create a Sprite
class Player(pygame.sprite.Sprite):
    def __init__(self):
          super().__init__() # calling the __init() in the func itself
          player_walk1=pygame.image.load('graphics/Player/player_walk_1.png').convert_alpha()
          player_walk2=pygame.image.load('graphics/Player/player_walk_2.png').convert_alpha()
          self.player_walk=[player_walk1,player_walk2]
          self.player_jump=pygame.image.load('graphics/Player/jump.png').convert_alpha()
          self.player_index=0 #pick from walk1 and walk2

          self.image=self.player_walk[self.player_index]
          self.rect=self.image.get_rect(midbottom=(80,300))
          self.gravity=0

    def player_input(self):
         keys=pygame.key.get_pressed()
         if keys[pygame.K_SPACE] and self.rect.bottom>=300: self.gravity=-20
    
    def apply_gravity(self):
         self.gravity += 1
         self.rect.y += self.gravity
         if self.rect.bottom>=300:self.rect.bottom=300
         
    def animation_state(self):
         if self.rect.bottom<300:
              self.image=self.player_jump
         else:
              self.player_index += 0.1
              if self.player_index>=len(self.player_walk): self.player_index=0
              self.image=self.player_walk[int(self.player_index)]

    def update(self):
         self.player_input()
         self.apply_gravity()
         self.animation_state()
         
class Obstacle(pygame.sprite.Sprite):
    def __init__(self,type): #type->fly or snail
          super().__init__()

          if type == 'fly':
               fly_1=pygame.image.load('graphics/Fly/Fly1.png')
               fly_2=pygame.image.load('graphics/Fly/Fly2.png')
               self.frames=[fly_1,fly_2]
               y_pos=210
          else:
               snail_1=pygame.image.load('graphics/snail/snail1.png').convert_alpha()
               snail_2=pygame.image.load('graphics/snail/snail2.png').convert_alpha()
               self.frames=[snail_1,snail_2]
               y_pos=300
   
          self.animation_index=0
          self.image=self.frames[self.animation_index]
          self.rect=self.image.get_rect(midbottom=(randint(900,1100),y_pos))
    
    def animation_state(self):
         self.animation_index +=0.1
         if self.animation_index>=len(self.frames): self.animation_index=0
         self.image=self.frames[int(self.animation_index)]
          
    def destroy(self):
         if self.rect.x<=-100: self.kill()
    def update(self):
         self.animation_state()
         self.rect.x -=5
         self.destroy()


def display_score():
     current_time=int(pygame.time.get_ticks()/1000)-start_time
     score_surf=test_font.render(f'Score:{current_time}',False,(64,64,64))
     score_rect=score_surf.get_rect(center=(400,50))
     screen.blit(score_surf,score_rect)
     return current_time

# def obstacle_movement(obstacle_list):
     if obstacle_list:#only if list is not empty
          for obstacle_rect in obstacle_list:
               obstacle_rect.x -=5

               if obstacle_rect.bottom==300: screen.blit(snail_surf,obstacle_rect)
               else: screen.blit(fly_surf,obstacle_rect)

            #    add only those obstacle in list which meet the contd:
               obstacle_list=[obstacle for obstacle in obstacle_list if obstacle.x>-100]

          return obstacle_list
     else: return []
     
# def collisions(player,obstacles):
     if obstacles:
          for obstacles_rect in obstacles:
               if player.colliderect(obstacles_rect): return False
     return True

def collision_sprite():#if collided sprite list->false
      if pygame.sprite.spritecollide(player.sprite,obstacle_group,False): 
           obstacle_group.empty()#restart with clear screen
           return False#player.sprite will only work for GroupSingle

      else:return True

def player_animation():
     global player_surf,player_index

   
 


pygame.init() 
screen=pygame.display.set_mode((800,400))
pygame.display.set_caption('Runner')
clock=pygame.time.Clock()

game_active=False 
start_time=0
score=0

#  2. Create a Group and sprite to it
player=pygame.sprite.GroupSingle() #creating a group for Player
player.add(Player()) # adding the sprite 'Player' in group

obstacle_group=pygame.sprite.Group()

sky_surface=pygame.image.load('graphics/Sky.png').convert_alpha()
ground_surface=pygame.image.load('graphics/ground.png').convert_alpha()

test_font=pygame.font.Font('font/Pixeltype.ttf',50)

# snail_frame_1=pygame.image.load('graphics/snail/snail1.png').convert_alpha()
# snail_frame_2=pygame.image.load('graphics/snail/snail2.png').convert_alpha()
# snail_frames=[snail_frame_1,snail_frame_2]
# snail_frame_index=0
# snail_surf=snail_frames[snail_frame_index]


# fly_frame_1=pygame.image.load('graphics/Fly/Fly1.png')
# fly_frame_2=pygame.image.load('graphics/Fly/Fly2.png')
# fly_frames=[fly_frame_1,fly_frame_2]
# fly_frame_index=0
# fly_surf=fly_frames[fly_frame_index]

# # fly_surf=fly_frames[fly_frame_index]

# obstacle_list_rect=[]

# player_walk1=pygame.image.load('graphics/Player/player_walk_1.png').convert_alpha()
# player_walk2=pygame.image.load('graphics/Player/player_walk_2.png').convert_alpha()
# player_walk=[player_walk1,player_walk2]
# player_jump=pygame.image.load('graphics/Player/jump.png').convert_alpha()
# player_index=0 #pick from walk1 and walk2

# player_surf=player_walk[player_index]
# player_rect=player_surf.get_rect(midbottom=(80,300))

# intro screen
player_gravity=0 #By Default
player_stand=pygame.image.load('graphics/Player/player_stand.png').convert_alpha()
player_stand=pygame.transform.rotozoom(player_stand,0,2)
player_stand_rect=player_stand.get_rect(center=(400,200))

title=test_font.render('Bhagam Bhag',False,(144, 238, 144))
title_rect=title.get_rect(center=(400,50))

game_msg=test_font.render('Press space to run',False,(144, 238, 144))
game_msg_rect=game_msg.get_rect(center=(400,320))


#timer
obstacle_timer=pygame.USEREVENT+1 
pygame.time.set_timer(obstacle_timer,1600)

# #Timers for obstacles
# snail_animation_timer=pygame.USEREVENT+2
# pygame.time.set_timer(snail_animation_timer,500)

# fly_animation_timer=pygame.USEREVENT+2
# pygame.time.set_timer(fly_animation_timer,200)

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            exit()

        if game_active:
            # if event.type == pygame.MOUSEBUTTONDOWN:
                # if player_rect.collidepoint(event.pos) and player_rect.bottom>=300:
                #         player_gravity=-22

            # if event.type==pygame.KEYDOWN:
                # if event.key==pygame.K_SPACE and player_rect.bottom>=300:
                #         player_gravity=-22

            if event.type==obstacle_timer:
                # adding a obstacle after a certain timer
                obstacle_group.add(Obstacle(choice(['fly','snail','snail','snail'])))# 'choice' select a option from a list of options
                
        #         if(randint(0,2)):#For 1 append snail
        #             obstacle_list_rect.append(snail_surf.get_rect(midbottom=(randint(900,1000),300)))
        #         else:#for 0 append fly
        #             obstacle_list_rect.append(fly_surf.get_rect(midbottom=(randint(900,1000),200)))
        #     if event.type==snail_animation_timer:
        #          if snail_frame_index==0:
        #                snail_frame_index=1
        #          else: snail_frame_index=0
        #          snail_surf=snail_frames[snail_frame_index]

        #     if event.type==fly_animation_timer:
        #          if fly_frame_index==0:
        #                fly_frame_index=1
        #          else: fly_frame_index=0
        #          fly_surf=fly_frames[fly_frame_index]
                  
        else:
            if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
                game_active = True
                start_time = int(pygame.time.get_ticks() / 1000)

        
    

    if game_active:
        screen.blit(sky_surface,(0,0)) 
        screen.blit(ground_surface,(0,300))

        score=display_score()

        # player_gravity += 1 #fall on way down exponentially
        # player_rect.y += player_gravity

        # if(player_rect.bottom>=300):player_rect.bottom=300
        # player_animation()
        # screen.blit(player_surf,player_rect)

# 3.Draw and update the sprite
        player.draw(screen)
        player.update()

        obstacle_group.draw(screen)
        obstacle_group.update()

# obstacle movement
        # obstacle_list_rect=obstacle_movement(obstacle_list_rect)

        game_active=collision_sprite()
        # game_active=collisions(player_rect,obstacle_list_rect)
    
    else:
         screen.fill((94,129,162))
         screen.blit(player_stand,player_stand_rect)
         screen.blit(title,title_rect)

# resetting the player positon 
        #  obstacle_list_rect.clear()
        #  player_rect.midbottom=(80,300)
         player_gravity=0
         
         score_msg=test_font.render(f'Score:{score}',False,(144, 238, 144))
         score_msg_rect=score_msg.get_rect(center=(400,320))

         if score==0: screen.blit(game_msg,game_msg_rect)
         else: screen.blit(score_msg,score_msg_rect)
           
    pygame.display.update()
    clock.tick(60)
    



