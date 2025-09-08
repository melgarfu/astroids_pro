import pygame 
import sys
from player import Player

from constants import *
from asteroid import Asteroid 
from asteroidfield import AsteroidField
from shot import Shot

updatable = pygame.sprite.Group() 
drawable = pygame.sprite.Group()
asteroids = pygame.sprite.Group()
shots = pygame.sprite.Group()
Player.containers = (updatable, drawable)
Asteroid.containers = (asteroids, updatable, drawable)
AsteroidField.containers = (updatable,)
Shot.containers = (shots, updatable, drawable)

def main():
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    clock = pygame.time.Clock()
    player = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)
    dt = 0

    asteroid_field = AsteroidField()
    
    while True: 
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        
        color = (0,0,0)
        screen.fill(color)
        

        updatable.update(dt)

        for asteroid in asteroids:
            for shot in shots:
                if shot.collision_check(asteroid): 
                    shot.kill()
                    asteroid.split()
            if player.collision_check(asteroid):
                print("Game over!")
                sys.exit()


        for item in drawable:
            item.draw(screen)
        pygame.display.flip()
        dt = clock.tick(60) / 1000
        
if __name__ == "__main__":
    main()
