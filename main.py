import pygame
import sys
from constants import SCREEN_WIDTH
from constants import SCREEN_HEIGHT
from constants import PLAYER_RADIUS
from player import Player
from logger import log_state
from asteroidfield import AsteroidField
from asteroid import Asteroid
from shot import Shot
from logger import log_event

def main():
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    clock = pygame.time.Clock()
    dt = 0.0
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()
    Player.containers = (updatable, drawable)
    Asteroid.containers = (asteroids, updatable, drawable)
    AsteroidField.containers = (updatable)
    Shot.containers = (shots, updatable, drawable)
    LeAsteroidField = AsteroidField()
    Player1 = Player((SCREEN_WIDTH / 2), (SCREEN_HEIGHT / 2))
    score = 0
    while True:
        log_state()
        updatable.update(dt)
        for ast in asteroids:
            if ast.collides_with(Player1) == True:
                log_event("player_hit")
                print("Game over!")
                print(f"Score: {score}")
                sys.exit()
            for sho in shots:
                if ast.collides_with(sho):
                    log_event("asteroid_shot")
                    ast.split()
                    sho.kill()
                    score += 1
        screen.fill("black")
        for sprite in drawable:
            sprite.draw(screen)
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        Player1.update(dt)
        Player1.draw(screen)
        pygame.display.flip()
        dt = clock.tick(60) / 1000
    
    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")

if __name__ == "__main__":
    main()
