
import pygame 
from asteroid import Asteroid
from asteroidfield import AsteroidField
from logger import log_state, log_event 
from constants import SCREEN_WIDTH, SCREEN_HEIGHT
from player import Player
from shot import Shot
import sys 

if __name__ == "__main__":
    pygame.init()
    clock = pygame.time.Clock()
    dt= 0
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    
    updatable = pygame.sprite.Group() 
    drawable = pygame.sprite.Group()
    Player.containers = (updatable, drawable)
    player= Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)
    
    asteroids = pygame.sprite.Group()
    Asteroid.containers = (asteroids, updatable, drawable)
    AsteroidField.containers = (updatable)

    shots = pygame.sprite.Group()
    Shot.containers = (shots, drawable, updatable)
    
    ast_field = AsteroidField()

    while True:
        log_state()
        for event in pygame.event.get():
            pass 
        pygame.Surface.fill(screen, 'black')
        
        
        for i in drawable:
            i.draw(screen)
        for i in updatable:
            i.update(dt)
        
        for i in asteroids:
            if i.collides_with(player)==True:
                log_event("player_hit")
                print("Game over!")
                sys.exit()
            for shot in shots:
                if i.collides_with(shot)==True:
                    log_event("asteroid_shot")
                    shot.kill()
                    i.split()


        pygame.display.flip()
        dt = clock.tick(60) / 1000.0
        
        # print(dt)

