import GY_Shifter_game
import pygame
from GY_util import *
coffini = pygame.image.load(resource_path("assets/sprites/coffin.png")).convert_alpha()
class coffin:
    def __init__(self,x,y):
        self.x = x
        self.y = y
        self.sprite = [coffini]
    def move(self,dx,dy,ghosts,particles):
        self.x = self.x + dx 
        self.y = self.y + dy
        for ghost in ghosts:
            if GY_Shifter_game.check_overlap(self,ghost):
                ghost.squash(particles)
        
