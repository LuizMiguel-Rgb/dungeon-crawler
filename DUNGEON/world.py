import pygame
import settings


class World: 

    def __init__(self):

        self.tile_size = 40

        self.map = [
            "####################",
            "#..................#",
            "#..................#",
            "#..................#",
            "#..................#",
            "#..................#",
            "#..................#",
            "#..................#",
            "#..................#",
            "#..................#",
            "#..................#",
            "#..................#",
            "#..................#",
            "#..................#",
            "####################"
        ]

    def draw (self, screen):
        for row_index, row in enumerate(self.map):

            for col_index, tile in enumerate(row):

                x = col_index * self.tile_size
                y =  row_index * self.tile_size

                if tile == "#":
                    color = (55, 48, 65)
                else:
                    color = (85, 78, 92)

                pygame.draw.rect(
                    screen,
                    color,
                    (x, y, self.tile_size, self.tile_size)
                )

