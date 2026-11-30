import math
from GY_Shifter_player import *
from GY_Shifter_coffin import *
import GY_Shifter_game
from GY_util import *
import random
ghost_left1 = pygame.image.load(resource_path("assets/sprites/ghost_1.png")).convert_alpha()
ghost_left2 = pygame.image.load(resource_path("assets/sprites/ghost_2.png")).convert_alpha()
ghost_right1 = pygame.transform.flip(ghost_left2,True,False)
ghost_right2 = pygame.transform.flip(ghost_left1,True,False)
squareghost_left1 = pygame.image.load(resource_path("assets/sprites/square_ghost_1.png")).convert_alpha()
squareghost_left2 = pygame.image.load(resource_path("assets/sprites/square_ghost_2.png")).convert_alpha()
squareghost_right1 = pygame.transform.flip(squareghost_left2,True,False)
squareghost_right2 = pygame.transform.flip(squareghost_left1,True,False)
squash_sound = pygame.mixer.Sound(resource_path("assets/audio/squash.wav"))
class ghost:
    def __init__(self,x,y):
        self.x = x
        self.y = y
        self.move_timer = 0
        self.squashed = False
        self.sprites = [
            [ghost_left1,ghost_right1],
            [ghost_left2,ghost_right2]
            ]
        self.cur_sprite = [0,1]
    def direction(self,players,coffins,grid,particles):
        player = players[0]
        dx = 0
        dy = 0
        if self.move_timer <= 0:
            if 0 < abs(player.x - self.x) <= abs(player.y - self.y) or player.y == self.y:
                if player.x > self.x:
                    dx = 1
                else:
                    dx = -1
            elif abs(player.y - self.y) > 0:
                if player.y > self.y:
                    dy =1
                else:
                    dy =-1
            self.move(dx,dy,players,coffins,particles)
            self.move_timer += 1
        else:
            self.move_timer -= 1
    def move(self,dx,dy,players,coffins,particles):
        if not self.squashed:
            self.x = self.x + dx 
            self.y = self.y + dy
            for player in players:
                if GY_Shifter_game.check_overlap(self,player):
                    player.alive = False
            for coffin in coffins:
                if GY_Shifter_game.check_overlap(self,coffin):
                    self.squash(particles)
            if dx == 1:
                self.cur_sprite[1] = 1
            elif dx == -1:
                self.cur_sprite[1] = 0
    def squash(self,particles):
        squash_sound.play()
        for part in range(1,random.randint(6,11)):
            p = particle(self.x,
                                self.y,
                                random.uniform(-1, 1),
                                random.uniform(-1, 1),
                                0.6,
                                20)
            particles.append(p)
        self.x = 99
        self.y = 99
        self.squashed = True
    def sprite_change(self):
        if self.cur_sprite[0] == 0:
            self.cur_sprite[0] = 1
        else:
            self.cur_sprite[0] = 0
    def update(self,players,coffins,grid,particles):
        self.direction(players,coffins,grid,particles)

class square_ghost(ghost):
    def __init__(self,x,y,loop,rotation):
        super().__init__(x,y)
        self.loop = loop
        self.rotation = rotation #clockwise or anticlockwise
        self.squashed = False
        self.sprites = [
            [squareghost_left1,squareghost_right1],
            [squareghost_left2,squareghost_right2]
            ]
        self.cur_sprite = [0,1]
    def direction(self,players,coffins,grid,particles):
        if self.loop == 0: #right
            dx = 1
            dy = 0
        elif self.loop == 1: #down
            dx = 0
            dy = 1
        elif self.loop == 2: #left
            dx = -1
            dy = 0
        elif self.loop == 3: #up
            dx = 0
            dy = -1
        self.move(dx,dy,players,coffins,particles)
        if self.loop == "clockwise":
            self.loop += 1
            if self.loop > 3:
                self.loop = 0
        else:
            self.loop -= 1
            if self.loop <0:
                self.loop = 3

class particle:
    def __init__(self,x,y,dx,dy,speed,time):
        self.x = x
        self.y = y
        self.dx = dx
        self.dy = dy
        self.speed = speed
        self.time = time
    def move(self):
        magnitude = (self.dx**2 + self.dy**2)**0.5
        if magnitude !=0:
            dx = self.dx / (magnitude*5)
            dy = self.dy / (magnitude*5)
            self.x += dx * self.speed
            self.y += dy * self.speed
        self.time -=1
            
        
            
