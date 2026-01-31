import pygame
from player import Player
from constants import SCREEN_WIDTH, SCREEN_HEIGHT, PLAYER_RADIUS, ASTEROID_MIN_RADIUS
from logger import log_state, log_event
from asteroidfield import AsteroidField
from asteroid import Asteroid
import sys
from shot import Shot

def main():
    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    game_time = pygame.time.Clock()
    dt = 0
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()
    Player.containers = (updatable, drawable)
    Asteroid.containers = (asteroids, updatable, drawable)
    AsteroidField.containers = (updatable) ## Asteroids will be positioned & spawned here (not drawn)
    Shot.containers = (drawable, updatable, shots)
    player = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2, PLAYER_RADIUS)
    enemy_info = AsteroidField()
    
    while True:
        log_state()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:  ## causes window to close with CLOSE button
                return
        screen.fill("black")
        updatable.update(dt)
        for rock in asteroids:
            if rock.collides_with(player):
                log_event("player_hit")
                sys.exit()
            for BB in shots:
                if rock.collides_with(BB):
                    log_event("asteroid_shot")
                    BB.kill()
                    if rock.radius > ASTEROID_MIN_RADIUS:
                        rock.split()         
                    rock.kill()
        for part_of_picture in drawable:
            part_of_picture.draw(screen)
        dt = game_time.tick(60) / 1000
        pygame.display.flip()

if __name__ == "__main__":
    main()
