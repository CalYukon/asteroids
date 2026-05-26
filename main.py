import pygame

from logger import log_state
from constants import *

def main():

    pygame.init()

    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

    while True:

        log_state()

        for event in pygame.event.get():
            pass

        screen.fill("black")

        pygame.display.flip()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return

    print("Starting Asteroids with pygame version: (%s)" %  pygame.version.ver)

    print(f"""Screen width: {SCREEN_WIDTH}
Screen height: {SCREEN_HEIGHT}""")

if __name__ == "__main__":
    main()
