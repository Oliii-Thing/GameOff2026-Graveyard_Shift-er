import pygame
import math
import random
import sys


x_border = 1280
y_border = 720
pygame.init()
pygame.mixer.init()
screen = pygame.display.set_mode((x_border,y_border))
pygame.display.set_caption("GRAVEYARD SHIFT-ER")
import GY_Shifter_game
from GY_Shifter_player import *
from GY_Shifter_coffin import *
from GY_Shifter_ghost import *
from GY_util import *


#fonts
titlefont = pygame.font.Font(resource_path("assets/font/Tiny5-Regular.ttf"),60)
menufont = pygame.font.Font(resource_path("assets/font/Tiny5-Regular.ttf"),40)
smallfont = pygame.font.Font(resource_path("assets/font/Tiny5-Regular.ttf"),20)


particles = []
idle_cooldown = 30
active = True
game_state = "menu"
clock = pygame.time.Clock()
FPS = 60
level = 1
wispa = pygame.image.load(resource_path("assets/sprites/wisp.png")).convert_alpha()
wispb = pygame.image.load(resource_path("assets/sprites/wispb.png")).convert_alpha()
skulla = pygame.image.load(resource_path("assets/sprites/skull1.png")).convert_alpha()###
skullb = pygame.image.load(resource_path("assets/sprites/skull2.png")).convert_alpha()###
skulls = [skulla,skullb]
wisps = [wispa,wispb]
crrntwisp = 0
while active:
    if game_state == "menu":
        #uhh set up title screen
        screen.fill((0,0,0))
        pygame.draw.line(screen,(252,252,252),(50,50),(1230,50), width=8)
        pygame.draw.line(screen,(252,252,252),(50,50),(50,670), width=8)
        pygame.draw.line(screen,(252,252,252),(1230,670),(1230,50), width=8)
        pygame.draw.line(screen,(252,252,252),(1230,670),(50,670), width=8)
        title = titlefont.render("GRAVEYARD SHIFT-ER",True,(252,252,252))
        titlebox = title.get_rect()
        titlebox.center = (x_border/2,y_border*0.3)
        screen.blit(title,titlebox)
        text = menufont.render("ENTER TO START",True,(252,252,252))
        textbox = text.get_rect()
        textbox.center = (x_border/2,y_border*0.6)
        screen.blit(text,textbox)
        text = menufont.render("ESC TO QUIT",True,(252,252,252))
        textbox = text.get_rect()
        textbox.center = (x_border/2,y_border*0.7)
        screen.blit(text,textbox)
        pygame.display.update()
        for event in pygame.event.get():
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    pygame.quit()
                    active = False
                if event.key == pygame.K_RETURN:
                    GY_Shifter_game.confirm_sound.play()
                    game_state = "game"
                    players, coffins, ghosts, grid = GY_Shifter_game.start_level(level)
                if event.key == pygame.QUIT:
                    active = False

                        
    if game_state == "game":
        for particle in particles:
            particle.move()
            particles[:]=(particle for particle in particles if particle.time > 0)
        if idle_cooldown <= 0:
            crrntwisp = GY_Shifter_game.frame_change(players,ghosts,crrntwisp)
            idle_cooldown = 30
        else:
            idle_cooldown -= 1
        GY_Shifter_game.display_grid(screen,players,coffins,ghosts,grid,x_border,y_border,particles,menufont,smallfont,level,crrntwisp,wisps)
        action = GY_Shifter_game.get_input(players,grid,coffins,particles)
        if isinstance(action, list):
            dx, dy = action
            action = GY_Shifter_game.update(dx,dy,players,coffins,ghosts,grid,particles)
            if not players[0].alive:
                GY_Shifter_game.display_grid(screen,players,coffins,ghosts,grid,x_border,y_border,particles,menufont,smallfont,level,crrntwisp,wisps)
                for i in range(0,15):
                    clock.tick(FPS)
                action = GY_Shifter_game.lose(screen,titlefont,menufont,x_border,y_border,skulls)
                if action == "restart":
                    players, coffins, ghosts, grid = GY_Shifter_game.start_level(level)
                elif action == "menu":
                    game_state = "menu"
        elif action == "restart":
            players, coffins, ghosts, grid = GY_Shifter_game.start_level(level)
        elif action == "menu":
            game_state = "menu"
        elif action == "quit":
            active = False
        if GY_Shifter_game.check_win(grid,coffins,ghosts,clock,FPS):
            if level != 0:
                GY_Shifter_game.display_grid(screen,players,coffins,ghosts,grid,x_border,y_border,particles,menufont,smallfont,level,crrntwisp,wisps)
                for i in range(0,10):
                    clock.tick(FPS)
                if level < 9:
                    level += 1
                    action = GY_Shifter_game.victory(screen,titlefont,menufont,x_border,y_border)
                    if action == "nxtlvl":
                        players, coffins, ghosts, grid = GY_Shifter_game.start_level(level)
                    elif action == "menu":
                        game_state = "menu"
                    elif action == "quit":
                        active = False
                else:
                    action = GY_Shifter_game.thxforplaying(screen,titlefont,menufont,x_border,y_border)
                    if action == "menu":
                        level = 1
                        game_state = "menu"
                    elif action == "quit":
                        active = False
        pygame.display.update()
    clock.tick(FPS)

pygame.quit()
sys.exit()
