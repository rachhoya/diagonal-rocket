import pygame
from pygame.locals import *
from time import *
import math
pygame.init()

WIDTH=600
HEIGHT=600
screen=pygame.display.set_mode((WIDTH,HEIGHT))

pygame.display.set_caption("Rocket")
player_x=225
player_y=200
keys=[False,False,False,False]
image=pygame.image.load("rocket.png")
image2=pygame.image.load("sky.png")

speed=5
while player_y<600:
    screen.blit(image2,(0,0))
    screen.blit(image,(player_x,player_y))
    
    pygame.display.update()
    move_x=0
    move_y=0
    
    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            pygame.quit
        if event.type==pygame.KEYDOWN:
            if event.key==K_UP:
                keys[0]=True
            elif event.key==K_LEFT:
                keys[1]=True
            elif event.key==K_DOWN:
                keys[2]=True
            elif event.key==K_RIGHT:
                keys[3]=True

        if event.type==pygame.KEYUP:
            if event.key==K_UP:
                keys[0]=False
            elif event.key==K_LEFT:
                keys[1]=False
            elif event.key==K_DOWN:
                keys[2]=False
            elif event.key==K_RIGHT:
                keys[3]=False

    if keys [0]:
        if player_y>0:
            move_y=-speed
    if keys [2]:
        if player_y<536:
            move_y=speed
    if keys [1]:
        if player_x>0:
            move_x=-speed
    if keys[3]:
        if player_x<536:
            move_x=speed

    if move_x!=0:
        if move_y!=0:
            move_x/=math.sqrt(2)
            move_y/=math.sqrt(2)
    player_x=player_x+move_x
    player_y=player_y+move_y

    player_y+=3

    sleep(0.05)

    pygame.display.update()
