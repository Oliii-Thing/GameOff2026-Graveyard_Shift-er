from GY_Shifter_player import *
from GY_Shifter_coffin import *
from GY_Shifter_ghost import *
import pygame
import random
from GY_util import *
grass = pygame.image.load(resource_path("assets/sprites/grass.png")).convert_alpha()
grave = pygame.image.load(resource_path("assets/sprites/grave.png")).convert_alpha()
mud = pygame.image.load(resource_path("assets/sprites/mud.png")).convert_alpha()
lose_sound = pygame.mixer.Sound(resource_path("assets/audio/lose.wav"))
win_sound = pygame.mixer.Sound(resource_path("assets/audio/win.wav"))
confirm_sound = pygame.mixer.Sound(resource_path("assets/audio/blip.wav"))
def start_level(level):
    players = []
    coffins = []
    ghosts = []
    grid = []
    # i know how this looks...
    if level == 1:
        players, coffins, ghosts, grid = start_level1(players, coffins, ghosts)
    elif level == 2:
        players, coffins, ghosts, grid = start_level2(players, coffins, ghosts)
    elif level == 3:
        players, coffins, ghosts, grid = start_level3(players, coffins, ghosts)
    elif level == 4:
        players, coffins, ghosts, grid = start_level4(players, coffins, ghosts)
    elif level == 5:
        players, coffins, ghosts, grid = start_level5(players, coffins, ghosts)
    elif level == 6:
        players, coffins, ghosts, grid = start_level6(players, coffins, ghosts)
    elif level == 7:
        players, coffins, ghosts, grid = start_level7(players, coffins, ghosts)
    elif level == 8:
        players, coffins, ghosts, grid = start_level8(players, coffins, ghosts)
    return players, coffins, ghosts, grid

def get_input(players,grid,coffins,particles):
    dx = 0
    dy = 0
    for event in pygame.event.get():
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_w:
                    dy = -1
                    dx = 0
                    return [dx,dy]
                elif event.key == pygame.K_s:
                    dy = 1
                    dx = 0
                    return [dx,dy]
                elif event.key == pygame.K_a:
                    dy = 0
                    dx = -1
                    return [dx,dy]
                elif event.key == pygame.K_d:
                    dy = 0
                    dx = 1
                    return [dx,dy]
                elif event.key == pygame.K_r:
                    return "restart"
                elif event.key == pygame.K_ESCAPE:
                    return "menu"
                if event.type == pygame.QUIT:
                    return "quit"

                    
def update(dx,dy,players,coffins,ghosts,grid,particles):
    for player in players:
        player.update(dx,dy,grid,coffins,ghosts,particles)
    for ghost in ghosts:
        ghost.update(players,coffins,grid,particles)

def display_grid(screen, players, coffins,ghosts, grid,x_border,y_border,particles,menufont,smallfont,level,crrntwisp,wisps):
    screen.fill((0,0,0))
    text = menufont.render("LEVEL: "+str(level),True,(252,252,252))
    textbox = text.get_rect()
    textbox.center = (300,200)
    screen.blit(text,textbox)
    text = menufont.render("PUSH ALL COFFINS",True,(252,252,252))
    textbox = text.get_rect()
    textbox.center = (300,350)
    screen.blit(text,textbox)
    text = menufont.render("SQUASH ALL GHOSTS",True,(252,252,252))
    textbox = text.get_rect()
    textbox.center = (300,450)
    screen.blit(text,textbox)
    text = smallfont.render("WASD to move",True,(252,252,252))
    textbox = text.get_rect()
    textbox.center = (300,500)
    screen.blit(text,textbox)
    text = smallfont.render("R to restart",True,(252,252,252))
    textbox = text.get_rect()
    textbox.center = (300,550)
    screen.blit(text,textbox)
    text = smallfont.render("esc to quit",True,(252,252,252))
    textbox = text.get_rect()
    textbox.center = (300,600)
    screen.blit(text,textbox)

    x_offset = 600
    y_offset = 70
    space_between = 64
    for i in range(len(grid)):
        for j in range(len(grid[i])):
            if grid[i][j] == "0" or grid[i][j] == "v":
                img = mud
                rect = img.get_rect(center=(j*space_between+x_offset,i*space_between+y_offset))
                rect.center = ((j*space_between+x_offset,i*space_between+y_offset))
                screen.blit(img,rect)
            elif grid[i][j] == "x":
                img = grass
                rect = img.get_rect(center=(j*space_between+x_offset,i*space_between+y_offset))
                rect.center = ((j*space_between+x_offset,i*space_between+y_offset))
                screen.blit(img,rect)
                img = grave
                rect = img.get_rect(center=(j*space_between+x_offset,i*space_between+y_offset))
                rect.center = ((j*space_between+x_offset,i*space_between+y_offset))
                screen.blit(img,rect)
            if grid[i][j] == "v":
                img = wisps[crrntwisp]
                rect = img.get_rect(center=(j*space_between+x_offset,i*space_between+y_offset))
                rect.center = ((j*space_between+x_offset,i*space_between+y_offset))
                screen.blit(img,rect)
            
    for player in players:
        img = player.sprites[player.cur_sprite[0]][player.cur_sprite[1]]
        rect = img.get_rect(center=(player.x*space_between+x_offset,player.y*space_between+y_offset))
        rect.center = ((player.x*space_between+x_offset,player.y*space_between+y_offset))
        screen.blit(img,rect)
    for coffin in coffins:
        img = coffin.sprite[0]
        rect = img.get_rect(center=(coffin.x*space_between+x_offset,coffin.y*space_between+y_offset))
        rect.center = ((coffin.x*space_between+x_offset,coffin.y*space_between+y_offset))
        screen.blit(img,rect)
    for ghost in ghosts:
        img = ghost.sprites[ghost.cur_sprite[0]][ghost.cur_sprite[1]]
        rect = img.get_rect(center=(ghost.x*space_between+x_offset,ghost.y*space_between+y_offset))
        rect.center = ((ghost.x*space_between+x_offset,ghost.y*space_between+y_offset))
        screen.blit(img,rect)
    for particle in particles:
        pygame.draw.circle(screen,(252,252,252),(particle.x*space_between+x_offset,particle.y*space_between+y_offset),5)

def check_win(grid,coffins,ghosts,clock,FPS):
    for coffin in coffins:
        if grid[coffin.y][coffin.x] != "v":
            return False
    for ghost in ghosts:
        if not ghost.squashed:
            return False
    return True
def check_overlap(object1,object2):
    if object1.x == object2.x and object1.y == object2.y:
        return True

def victory(screen,titlefont,menufont,x_border,y_border):
    win_sound.play()
    screen.fill((0,0,0))
    pygame.draw.line(screen,(252,252,252),(50,50),(1230,50), width=8)
    pygame.draw.line(screen,(252,252,252),(50,50),(50,670), width=8)
    pygame.draw.line(screen,(252,252,252),(1230,670),(1230,50), width=8)
    pygame.draw.line(screen,(252,252,252),(1230,670),(50,670), width=8)
    title = titlefont.render("LEVEL COMPLETE!",True,(252,252,252))
    titlebox = title.get_rect()
    titlebox.center = (x_border/2,y_border*0.3)
    screen.blit(title,titlebox)
    text = menufont.render("ENTER FOR NEXT LEVEL",True,(252,252,252))
    textbox = text.get_rect()
    textbox.center = (x_border/2,y_border*0.6)
    screen.blit(text,textbox)
    text = menufont.render("ESC TO QUIT",True,(252,252,252))
    textbox = text.get_rect()
    textbox.center = (x_border/2,y_border*0.7)
    screen.blit(text,textbox)
    pygame.display.update()
    while True:
        for event in pygame.event.get():
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_RETURN:
                    confirm_sound.play()
                    return "nxtlvl"
                if event.key == pygame.K_ESCAPE:
                    return "menu"
                if event.key == pygame.QUIT:
                    return "quit"

def lose(screen,titlefont,menufont,x_border,y_border,skulls):
    lose_sound.play()
    screen.fill((0,0,0))
    pygame.draw.line(screen,(252,252,252),(50,50),(1230,50), width=8)
    pygame.draw.line(screen,(252,252,252),(50,50),(50,670), width=8)
    pygame.draw.line(screen,(252,252,252),(1230,670),(1230,50), width=8)
    pygame.draw.line(screen,(252,252,252),(1230,670),(50,670), width=8)
    img = skulls[random.randint(0,1)]
    rect = img.get_rect(center = (x_border/2,y_border*0.47))
    rect.center = ((x_border/2,y_border*0.47))
    screen.blit(img,rect)
    title = titlefont.render("YOU GOT SPOOKED!!!",True,(252,252,252))
    titlebox = title.get_rect()
    titlebox.center = (x_border/2,y_border*0.3)
    screen.blit(title,titlebox)
    text = menufont.render("ENTER TO RESTART",True,(252,252,252))
    textbox = text.get_rect()
    textbox.center = (x_border/2,y_border*0.6)
    screen.blit(text,textbox)
    text = menufont.render("ESC TO QUIT",True,(252,252,252))
    textbox = text.get_rect()
    textbox.center = (x_border/2,y_border*0.7)
    screen.blit(text,textbox)
    pygame.display.update()
    while True:
        for event in pygame.event.get():
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_RETURN:
                    confirm_sound.play()
                    return "restart"
                if event.key == pygame.K_ESCAPE:
                    return "menu"
                if event.key == pygame.QUIT:
                    return "quit"

def frame_change(players,ghosts,crrntwisp):
    for player in players:
        player.sprite_change()
    for ghost in ghosts:
        ghost.sprite_change()
    if crrntwisp == 0:
        crrntwisp = 1
    elif crrntwisp == 1:
        crrntwisp = 0
    return crrntwisp

def set_whole_row(grid,row,value):
    for i in range(0,len(grid)):
        grid[row][i] = value

def set_whole_clmn(grid,clmn,value):
    for i in range(0,len(grid)):
        grid[i][clmn] = value


def start_level1(players,coffins,ghosts):
    rows, colms = 10,10
    grid = [["0" for _ in range(colms)] for _ in range(rows)]
    set_whole_row(grid,0,"x")
    set_whole_row(grid,9,"x")
    set_whole_clmn(grid,0,"x")
    set_whole_clmn(grid,9,"x")
    grid[1][4] = grid[1][5] = "v"
    grid[3][1] = grid[3][2] = grid[3][3] = grid[6][6] = grid[6][7] = grid[6][8]= "x"
    c = coffin(2,4)
    coffins.append(c)
    c = coffin(6,7)
    coffins.append(c)
    p = player(4,8)
    players.append(p)
    return players, coffins, ghosts, grid
    
    
def start_level3(players,coffins,ghosts):
    rows, colms = 10,10
    grid = [["0" for _ in range(colms)] for _ in range(rows)]
    set_whole_row(grid,0,"x")
    set_whole_row(grid,9,"x")
    set_whole_row(grid,1,"x")
    set_whole_row(grid,8,"x")
    set_whole_row(grid,7,"x")
    set_whole_clmn(grid,0,"x")
    set_whole_clmn(grid,9,"x")
    set_whole_clmn(grid,1,"x")
    set_whole_clmn(grid,8,"x")
    set_whole_clmn(grid,7,"x")
    grid[2][2] = grid[3][2] = grid[2][3] = grid[3][3] = grid[2][5] = "x"
    grid[5][3] = grid[3][5] = grid[5][6] = "v"
    c = coffin(4,3)
    coffins.append(c)
    c = coffin(3,4)
    coffins.append(c)
    c = coffin(5,5)
    coffins.append(c)
    p = player(4,2)
    players.append(p)
    g = ghost(6,2)
    ghosts.append(g)
    return players, coffins, ghosts, grid

def start_level2(players,coffins,ghosts):
    rows, colms = 10,10
    grid = [["0" for _ in range(colms)] for _ in range(rows)]
    set_whole_clmn(grid,0,"x")
    set_whole_clmn(grid,8,"x")
    set_whole_clmn(grid,9,"x")
    set_whole_row(grid,0,"x")
    set_whole_row(grid,9,"x")
    grid[3][2] = grid[4][2] = grid[3][6] = grid[6][4] = grid[6][5] = grid[5][4] = grid[5][5] = grid[7][5] = grid[8][5] =  "x"
    grid[1][3] = grid[8][7] = "v"
    c = coffin(3,7)
    coffins.append(c)
    c = coffin(5,3)
    coffins.append(c)
    p = player(1,1)
    players.append(p)
    g = ghost(3,5)
    ghosts.append(g)
    g = ghost(7,4)
    ghosts.append(g)
    return players, coffins, ghosts, grid

def start_level4(players,coffins,ghosts):
    rows, colms = 10,10
    grid = [["0" for _ in range(colms)] for _ in range(rows)]
    set_whole_row(grid,0,"x")
    set_whole_row(grid,9,"x")
    set_whole_clmn(grid,0,"x")
    set_whole_clmn(grid,9,"x")
    grid[4][4] = grid[4][5] = grid[5][4] = grid[5][5] = "x"
    grid[6][4] = grid[6][5] = grid[6][6] = grid[5][6] = "v"
    c = coffin(2,2)
    coffins.append(c)
    c = coffin(3,4)
    coffins.append(c)
    c = coffin(4,3)
    coffins.append(c)
    c = coffin(7,7)
    coffins.append(c)
    p = player(3,3)
    players.append(p)
    g = ghost(1,1)
    ghosts.append(g)
    g = ghost(1,8)
    ghosts.append(g)
    g = ghost(8,1)
    ghosts.append(g)
    g = ghost(8,8)
    ghosts.append(g)
    return players, coffins, ghosts, grid


def start_level5(players,coffins,ghosts):
    rows, colms = 10,10
    grid = [["0" for _ in range(colms)] for _ in range(rows)]
    set_whole_row(grid,0,"x")
    set_whole_row(grid,9,"x")
    set_whole_clmn(grid,0,"x")
    set_whole_clmn(grid,9,"x")
    grid[3][1] = grid[4][1] = grid[5][1] = grid[6][1] = grid[4][2] = grid[5][2] = grid[6][2] = grid[4][3] = grid[5][3] = grid[4][4] = grid[5][4] = grid[6][4] = grid[5][5] = grid[4][5] = "x" 
    grid[2][2] = grid[3][4] = grid[6][3] = "v"
    c = coffin(6,2)
    coffins.append(c)
    c = coffin(7,2)
    coffins.append(c)
    c = coffin(7,3)
    coffins.append(c)
    p = player(3,6)
    players.append(p)
    g = square_ghost(4,8,3,"clockwise")
    ghosts.append(g)
    g = square_ghost(5,7,3,"clockwise")
    ghosts.append(g)
    g = square_ghost(6,5,3,"clockwise")
    ghosts.append(g)
    g = square_ghost(8,5,3,"anticlockwise")
    ghosts.append(g)
    return players, coffins, ghosts, grid

def start_level6(players,coffins,ghosts):
    rows, colms = 10,10
    grid = [["0" for _ in range(colms)] for _ in range(rows)]
    set_whole_row(grid,0,"x")
    set_whole_row(grid,1,"x")
    set_whole_row(grid,8,"x")
    set_whole_row(grid,9,"x")
    set_whole_clmn(grid,0,"x")
    set_whole_clmn(grid,1,"x")
    set_whole_clmn(grid,9,"x")
    grid[2][2] = grid[3][2] = grid[4][2] = grid[2][3] = grid[6][6] = grid[7][6] = grid[7][5] = "x"
    grid[6][2] = grid[3][3] = grid[7][3] = grid[2][8] = "v"
    c = coffin(4,3)
    coffins.append(c)
    c = coffin(6,5)
    coffins.append(c)
    c = coffin(7,6)
    coffins.append(c)
    c = coffin(8,6)
    coffins.append(c)
    p = player(7,7)
    players.append(p)
    g = square_ghost(4,5,2,"anticlockwise")
    ghosts.append(g)
    g = ghost(4,4)
    ghosts.append(g)
    g = ghost(5,3)
    ghosts.append(g)
    return players, coffins, ghosts, grid


def start_level7(players,coffins,ghosts):
    rows, colms = 10,10
    grid = [["0" for _ in range(colms)] for _ in range(rows)]
    set_whole_row(grid,0,"x")
    set_whole_row(grid,4,"x")
    set_whole_row(grid,5,"x")
    set_whole_row(grid,8,"x")
    set_whole_row(grid,9,"x")
    set_whole_clmn(grid,0,"x")
    set_whole_clmn(grid,1,"x")
    set_whole_clmn(grid,2,"x")
    set_whole_clmn(grid,7,"x")
    set_whole_clmn(grid,8,"x")
    set_whole_clmn(grid,9,"x")
    grid[4][6] = grid[5][6] = grid[5][3] = grid[1][7] = grid[2][7] = grid[6][7] = grid[7][7] = grid[5][1] = grid[4][5] = "0"
    grid[1][5] = grid[1][4] = grid[4][6] = grid[7][3] = "v"
    c = coffin(6,1)
    coffins.append(c)
    c = coffin(4,2)
    coffins.append(c)
    c = coffin(6,6)
    coffins.append(c)
    c = coffin(6,4)
    coffins.append(c)
    p = player(6,5)
    players.append(p)
    g = ghost(1,5)
    ghosts.append(g)
    g = square_ghost(3,7,0,"anticlockwise")
    ghosts.append(g)
    return players, coffins, ghosts, grid


def start_level8(players,coffins,ghosts):
    rows, colms = 10,10
    grid = [["0" for _ in range(colms)] for _ in range(rows)]
    set_whole_row(grid,0,"x")
    set_whole_row(grid,1,"x")
    set_whole_row(grid,2,"x")
    set_whole_row(grid,8,"x")
    set_whole_row(grid,9,"x")
    set_whole_clmn(grid,0,"x")
    set_whole_clmn(grid,1,"x")
    set_whole_clmn(grid,8,"x")
    set_whole_clmn(grid,9,"x")
    grid[3][2] = grid[3][3] = grid[5][5] = grid[7][7] = grid[7][3] = "x"
    grid[7][2] = grid[7][4] = grid[3][5] = grid[4][6] = "v"
    c = coffin(3,4)
    coffins.append(c)
    c = coffin(6,3)
    coffins.append(c)
    c = coffin(5,6)
    coffins.append(c)
    c = coffin(5,4)
    coffins.append(c)
    p = player(2,4)
    players.append(p)
    g = square_ghost(2,7,3,"clockwise")
    ghosts.append(g)
    g = square_ghost(6,5,1,"anticlockwise")
    ghosts.append(g)
    return players, coffins, ghosts, grid
    
def thxforplaying(screen,titlefont,menufont,x_border,y_border):
    screen.fill((0,0,0))
    pygame.draw.line(screen,(252,252,252),(50,50),(1230,50), width=8)
    pygame.draw.line(screen,(252,252,252),(50,50),(50,670), width=8)
    pygame.draw.line(screen,(252,252,252),(1230,670),(1230,50), width=8)
    pygame.draw.line(screen,(252,252,252),(1230,670),(50,670), width=8)
    title = titlefont.render("THANK YOU FOR PLAYING!",True,(252,252,252))
    titlebox = title.get_rect()
    titlebox.center = (x_border/2,y_border*0.3)
    screen.blit(title,titlebox)
    text = menufont.render("ESC TO QUIT",True,(252,252,252))
    textbox = text.get_rect()
    textbox.center = (x_border/2,y_border*0.6)
    screen.blit(text,textbox)
    pygame.display.update()
    while True:
        for event in pygame.event.get():
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    return "menu"
                if event.key == pygame.QUIT:
                    return "quit"
