import random
import pygame
import sys

WIDTH = 640
HEIGHT = 480


class Player():
    def __init__(self, pos=(0,0), sprite_path = "temporary_player.png"):
        self.pos = pygame.Vector2(pos)
        self.speed = 10.0
        self.img = pygame.image.load(sprite_path).convert_alpha()
        

    def draw(self, screen):
        screen.blit(self.img, self.pos)
    
    def move(self, dir):
        self.pos = self.pos + (dir * self.speed)

    def get_rect(self):
        return self.img.get_rect(topleft=self.pos)

def main():
    pygame.init()
    clock = pygame.time.Clock()
    screen = pygame.display.set_mode((WIDTH, HEIGHT), pygame.RESIZABLE)
    fullscreen = False
    pygame.display.set_caption("Space Ship Shooter")

    
    player = Player((WIDTH//2, HEIGHT//2), sprite_path="temporary_player.png")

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
            if event.type == pygame.VIDEORESIZE:
                if not fullscreen:
                    screen = pygame.display.set_mode((event.w, event.h), pygame.RESIZABLE)
            if keys[pygame.K_f]:
                fullscreen = not fullscreen
                if fullscreen:
                    screen = pygame.display.set_mode((screen.get_width(), screen.get_height()), pygame.RESIZABLE)
                else:
                     screen = pygame.display.set_mode((screen.get_width(), screen.get_height()), pygame.RESIZABLE)
        
        screen.fill((0,0,0))
        player.draw(screen)
        pygame.display.flip()
        clock.tick(60)

        


if __name__ == "__main__":
    main()