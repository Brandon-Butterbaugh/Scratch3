import pygame
from constants import *
from piece import Piece
from board import Board



def main():
    pygame.init()

    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    pieces = pygame.sprite.Group()

    Piece.containers = (pieces, updatable, drawable)
    Board.containers = (updatable)

    #piece = Piece(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2, 20)
    board = Board()

    print("Starting Scratch3!")
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    board.fill()
    
    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        pygame.Surface.fill(screen, (0,0,0))
        for x in drawable:
            x.draw(screen)
        pygame.display.flip()


if __name__ == "__main__":
    main()