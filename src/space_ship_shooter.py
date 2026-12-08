import random
import pygame
import sys

WIDTH = 900
HEIGHT = 900

class Player():
    def __init__(self, pos=(0,0), sprite_path = "temporary_player.png"):
        self.speed = 10.0
        self.img = pygame.image.load(sprite_path).convert_alpha()
        self.rect = self.img.get_rect(center=pos)
        self.rect.inflate_ip(-10, -10)
        

    def draw(self, screen):
        img_rect = self.img.get_rect(center=self.rect.center)
        
        screen.blit(self.img, img_rect)
        #pygame.draw.rect(screen, (255,0,0), self.rect, 2) 
        #pygame.draw.rect(screen, (0,255,0), img_rect, 2)
    
    def move(self, dir):
        self.rect.x += dir.x * self.speed
        self.rect.y += dir.y * self.speed

        self.rect.clamp_ip(pygame.Rect(0,0, WIDTH, HEIGHT))
    
    def get_rect(self):
        return self.rect

    def player_movement(player):
        direction = pygame.Vector2(0,0)
        keys = pygame.key.get_pressed()
        if keys[pygame.K_LEFT]:
            direction.x -= 1
        if keys[pygame.K_RIGHT]:
            direction.x += 1
        if keys[pygame.K_DOWN]:
            direction.y += 1
        if keys[pygame.K_UP]:
            direction.y -= 1
        if direction.length() > 0:
            direction = direction.normalize()
        
        player.move(direction)


class Projectile():
    def __init__(self, pos, sprite_path = "pellet.png"):
        self.img = pygame.image.load(sprite_path).convert_alpha()
        self.rect = self.img.get_rect(center=pos)
        self.speed = 15

    def update(self):
        self.rect.y -= self.speed

    def draw(self, screen):
        screen.blit(self.img, self.rect)

    def off_screen(self):
        return self.rect.bottom < 0

class Asteroid():
    def __init__(self, pos, sprite_path="Asteroid.png"):
        self.img = pygame.image.load(sprite_path).convert_alpha()
        self.rect = self.img.get_rect(center=pos)
        self.speed = 2

    def update(self):
        self.rect.y += self.speed

    def draw(self, screen):
        screen.blit(self.img, self.rect)

    def off_screen(self):
        return self.rect.top > HEIGHT

def update_projectiles(pellets):
    for pellet in pellets:
        pellet.update()   
    return [pellet for pellet in pellets if not pellet.off_screen()]


def main():
    pygame.init()
    clock = pygame.time.Clock()
    screen = pygame.display.set_mode((WIDTH, HEIGHT), pygame.RESIZABLE)
    fullscreen = False
    pygame.display.set_caption("Space Ship Shooter")
    pellets = []
    asteroids = []
    score = 0
    asteroid_timer = 0
    game_over = False
    
    font = pygame.font.Font(None, 36)
    
    player = Player((WIDTH//2, HEIGHT//2), sprite_path="temporary_player.png")

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_z:
                    pellets.append(Projectile((player.rect.centerx, player.rect.top)))
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_r and game_over:
                    pellets = []
                    asteroids = []

                    score = 0
                    asteroid_timer = 0

                    player = Player((WIDTH//2, HEIGHT//2), sprite_path="temporary_player.png")
                    game_over = False
            #if event.type == pygame.VIDEORESIZE:
                #if not fullscreen:
                    #screen = pygame.display.set_mode((event.w, event.h), pygame.RESIZABLE)
            #if pygame.key.get_pressed()[pygame.K_f]:
                #fullscreen = not fullscreen
                #if fullscreen:
                    #screen = pygame.display.set_mode((screen.get_width(), screen.get_height()), pygame.RESIZABLE)
                #else:
                    #screen = pygame.display.set_mode((screen.get_width(), screen.get_height()), pygame.RESIZABLE)

        if not game_over:
            Player.player_movement(player)
        
            pellets = update_projectiles(pellets)        
        
            asteroid_timer +=1

            if asteroid_timer >= 50:
                asteroid_timer = 0
                asteroids.append(Asteroid((random.randint(50, WIDTH -50), -50)))
            for asteroid in asteroids:
                asteroid.update()
            asteroids = [asteroid for asteroid in asteroids if not asteroid.off_screen()]
        
        
        
        screen.fill((0,0,0))
        if not game_over:
            player.draw(screen)
            for pellet in pellets:
                pellet.draw(screen)
            for asteroid in asteroids:
                asteroid.draw(screen)

            for asteroid in asteroids[:]:
                for pellet in pellets[:]:
                    if asteroid.rect.colliderect(pellet.rect):

                        asteroids.remove(asteroid)
                        pellets.remove(pellet)
                        score += 1

                        break
            for asteroid in asteroids:    
                if asteroid.rect.colliderect(player.rect):
                    game_over = True
                    break
            
            score_text = font.render(f"Score: {score}", True, (255, 255, 255))
            screen.blit(score_text, (10, 10))
        else:
            game_over_text = font.render("GAME OVER", True, (255,0,0))
            score_text = font.render(f"Final Score: {score}",True, (255,255,255))
            restart_text = font.render("Press 'R' to Restart", True, (0,114,255))
            screen.blit(game_over_text, (WIDTH//2 - game_over_text.get_width() //2, WIDTH //2 - 50))
            screen.blit(score_text, (WIDTH//2 - game_over_text.get_width() //2, WIDTH //2))
            screen.blit(restart_text, (WIDTH//2 - game_over_text.get_width() //2, WIDTH //2 + 50))
        pygame.display.flip()
        clock.tick(60)

        


if __name__ == "__main__":
    main()