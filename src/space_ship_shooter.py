import random
import pygame
import sys

WIDTH = 640
HEIGHT = 480


class Player():
    def __init__(self, pos=(0,0)):
        self.pos = pygame.Vector2(pos)
        self.speed = 10.0

    def move(self, dir):
        self.pos = self.pos + (dir * self.speed)




def main():
    pygame.init()
    clock = pygame.time.Clock()
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("Space Ship Shooter")
    
    player = Player((WIDTH//2, HEIGHT//2))

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
        keys = pygame.key.get_pressed()
        if keys[pygame.K_LEFT]:
            player.move(pygame.Vector2(-1,0))
        if keys[pygame.K_RIGHT]:
            player.move(pygame.Vector2(1,0))
        if keys[pygame.K_DOWN]:
            player.move(pygame.Vector2(0,1))
        if keys[pygame.K_UP]:
            player.move(pygame.Vector2(0,-1))

if __name__ == "__main__":
    main()