import pygame
from constants import *
from piece import Piece

# Create and place pieces
class Board(pygame.sprite.Sprite):   
      
    def __init__(self):
        self.rows = []
        pygame.sprite.Sprite.__init__(self, self.containers)

    def fill(self):
        for i in range(NUM_ROWS):
            self.rows.append(Piece((SCREEN_WIDTH / NUM_COLUMNS)+(i * SCREEN_WIDTH / NUM_COLUMNS)- 80,
                                    SCREEN_HEIGHT / NUM_ROWS,
                                    20
                                )
                            )