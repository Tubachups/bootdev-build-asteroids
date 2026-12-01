from constants import SCREEN_HEIGHT, SCREEN_WIDTH, PLAYER_RADIUS
from logger import log_event, log_state
from player import Player
from asteroid import Asteroid
from asteroidfield import AsteroidField
from shot import Shot

import pygame
import sys

def main():
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH,SCREEN_HEIGHT))
    clock = pygame.time.Clock()
    dt = 0.0
    
    x = SCREEN_WIDTH / 2
    y = SCREEN_HEIGHT / 2
    
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()
    
    
    AsteroidField.containers = updatable
    Player.containers = (updatable,drawable)
    Shot.containers = (shots, updatable,drawable)
    Asteroid.containers = (asteroids, updatable, drawable)
    
    player = Player(x,y,PLAYER_RADIUS)
    AsteroidField()
    
    while True:
        log_state()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        
        screen.fill('black')
        
        updatable.update(dt)
        
        for asteroid in asteroids:
            if (asteroid.collides_with(player)):
                log_event('player_hit')
                print('Game over')
                sys.exit()
                
        for asteroid in asteroids:
            for shot in shots:
                if (asteroid.collides_with(shot)):
                    asteroid.split()
                    shot.kill()
        
        for sprite in drawable:
            sprite.draw(screen)
            
        
        pygame.display.flip()
        
        dt = clock.tick(60) / 1000
        print(dt)
    
if __name__ == "__main__":
    main()
