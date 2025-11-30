import pygame
import sys
from constants import SCREEN_WIDTH, SCREEN_HEIGHT, PLAYER_RADIUS
from logger import log_state, log_event
from player import Player
from asteroid import Asteroid
from asteroidfield import AsteroidField
from shot import Shot


pygame.init()



def main():
    print(f"Starting Asteroids with pygame version {pygame.version.ver}")
    print(
    """Screen width: 1280
Screen height: 720"""
    )
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    Clock = pygame.time.Clock()
    dt = 0
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()
    Shot.containers = (shots, updatable, drawable)
    Asteroid.containers = (asteroids, updatable, drawable)
    AsteroidField.containers = (updatable,)
    Player.containers = (updatable, drawable)
    field_1 = AsteroidField()
    player_1 = Player((SCREEN_WIDTH / 2), (SCREEN_HEIGHT / 2))
    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        log_state()
        for thing in asteroids:
            if thing.collides_with(player_1):
                log_event("player_hit")
                print("Game over!")
                sys.exit()
        for aster in asteroids:
            for shot in shots:
                if shot.collides_with(aster):
                    log_event("asteroid_shot")
                    aster.split()
                    shot.kill()
        screen.fill("black")
        for thing in updatable:
            thing.update(dt)
        for thing in drawable:
            thing.draw(screen)
        for thing in shots:
            thing.draw(screen)
        pygame.display.flip()
        dt = Clock.tick(60)/1000





if __name__ == "__main__":
    main()
