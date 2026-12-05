import random
import pygame
import sys

WIDTH = 640
HEIGHT = 480


class Player():
    def __init__(self, pos=(0,0)):
        self.pos = pygame.Vector2(pos)
        self.speed = 10.0




def main():
    pygame.init()
    clock = pygame.time.Clock()
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("Space Ship Shooter")

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
        

if __name__ == "__main__":
    main()