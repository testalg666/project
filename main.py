from pygame import *
import time as tm
from random import random
font.init()
clock = time.Clock()
window = display.set_mode((700, 500))

class GameSprite(sprite.Sprite):
    def __init__(self, player_image,player_x,player_y,player_speed=1,w=65,h=65):
        super().__init__()
        self.image = transform.scale(image.load(player_image), (w, h))    
        self.speed = player_speed
        self.rect = self.image.get_rect()
        self.rect.x = player_x
        self.rect.y = player_y 
        self.tir = 1
        self.copy = []
    def update(self):
        if self.rect.y < 435:
            self.rect.y += self.speed
        self.copy = brainrots + []
        if self in self.copy:
            self.copy.remove(self)
        for i in self.copy:
            if self.rect.colliderect(i.rect):
                if self in brainrots:
                    brainrots.remove(self)
                    self.kill()
                if i in brainrots:
                    brainrots.remove(i)
                    i.kill()
                break
        window.blit(self.image, (self.rect.x, self.rect.y))
    def colliderect(self, aboba):
        return sprite.collide_rect(self, aboba)
    def metamorph(self):
        self.kill()
        if sprite.groupcollide(gr, gr,False,False):
            self.kill()
        gr.add(self)
brainrots = []
gr = sprite.Group()
game = True
finish = True
while game:
    if finish:
        window.fill((12,55,221))
        gr.update()
    for e in event.get():
        if e.type == QUIT:
            game = False
        if e.type == MOUSEBUTTONDOWN and e.button == 1:
            x,y = e.pos
            brbrbr = GameSprite('negr.png',x,y)
            brainrots.append(brbrbr)
            gr.add(brbrbr)
    display.update()
    clock.tick(1488)