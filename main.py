
import pygame
import sys
from code.game import Game


def main():
    pygame.init()

    jogo = Game()
    jogo.run()

    pygame.quit()
    sys.exit()


if __name__ == "__main__":
    main()