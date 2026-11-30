import pygame
import GY_Shifter_game
from GY_Shifter_coffin import *
from GY_util import *
crow_right1 = pygame.image.load(resource_path("assets/sprites/crow_1.png")).convert_alpha()
crow_right2 = pygame.image.load(resource_path("assets/sprites/crow_2.png")).convert_alpha()
crow_left1 = pygame.transform.flip(crow_right1,True,False)
crow_left2 = pygame.transform.flip(crow_right2,True,False)
move_sound = pygame.mixer.Sound(resource_path("assets/audio/move.wav"))
move_fail_sound = pygame.mixer.Sound(resource_path("assets/audio/failmove.wav"))
class player:
    def __init__(self,x,y):
        self.x = x
        self.y = y
        self.alive = True
        self.sprites = [
            [crow_left1,crow_right1],
            [crow_left2,crow_right2]
            ]
        self.cur_sprite = [0,1]
    def move(self,dx,dy,grid,coffins,ghosts,particles):
        target_x = dx + self.x
        target_y = dy + self.y
        if not (0 <= target_x < len(grid[0]) and 0 <= target_y < len(grid)): #check if move is out of bounds
            move_fail_sound.play()
            return
        if grid[target_y][target_x] == "x": #check if object ahead
            move_fail_sound.play()
            return
        coffin_to_push = None
        for coffin in coffins:
            if coffin.x == target_x and coffin.y == target_y:
                coffin_to_push = coffin
                break
        if coffin_to_push is not None:
            coffin_target_x = coffin_to_push.x + dx
            coffin_target_y = coffin_to_push.y + dy
            if not (0 <= coffin_target_y < len(grid) and 0 <= coffin_target_x < len(grid[0])):#check if coffin move is out of bounds
                move_fail_sound.play()
                return
            if grid[coffin_target_y][coffin_target_x] == "x": #check if object ahead
                move_fail_sound.play()
                return
            for othercoffin in coffins:
                #if othercoffin is coffin_to_push: 
                    #continue
                if coffin_target_x == othercoffin.x and coffin_target_y == othercoffin.y: #check if no other coffin ahead
                    move_fail_sound.play()
                    return
            coffin_to_push.move(dx,dy,ghosts,particles) #push coffin
        self.x = self.x + dx 
        self.y = self.y + dy #move player
        move_sound.play()
        for ghost in ghosts:
            if GY_Shifter_game.check_overlap(self,ghost):
                self.alive = False
        
        if dx == 1:
            self.cur_sprite[1] = 1
        elif dx == -1:
            self.cur_sprite[1] = 0
            

    def sprite_change(self):
        if self.cur_sprite[0] == 0:
            self.cur_sprite[0] = 1
        else:
            self.cur_sprite[0] = 0

    def update(self,dx,dy,grid,coffins,ghosts,particles):
        self.move(dx,dy,grid,coffins,ghosts,particles)


