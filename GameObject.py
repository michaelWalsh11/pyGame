import pygame

class GameObject:
    def __init__(self, x, y, width, height, color=(0, 255, 0)):
        self.rect = pygame.Rect(x, y, width, height)
        self.color = color

    def draw(self, screen):
        pygame.draw.rect(screen, self.color, self.rect)

    def check_collision(self, player_rect, velX, velY, screen_height):
        hittingWall = False
        groundY = screen_height
        wallSide = 0  # -1 = left wall, +1 = right wall

        # --- LAND ON TOP ---
        if self.rect.top <= player_rect.bottom <= self.rect.top + 20 and \
           player_rect.right > self.rect.left and player_rect.left < self.rect.right and velY >= 0:
            velY = 0
            player_rect.bottom = self.rect.top
            groundY = self.rect.top

        # --- HIT CEILING ---
        elif self.rect.bottom >= player_rect.top >= self.rect.bottom - 20 and \
             player_rect.right > self.rect.left and player_rect.left < self.rect.right and velY < 0:
            velY = 0
            player_rect.top = self.rect.bottom

        # --- HIT LEFT WALL ---
        elif self.rect.left <= player_rect.right <= self.rect.left + 10 and \
             player_rect.bottom > self.rect.top and player_rect.top < self.rect.bottom:
            player_rect.right = self.rect.left
            velX = 0
            hittingWall = True
            wallSide = -1  # left wall

        # --- HIT RIGHT WALL ---
        elif self.rect.right >= player_rect.left >= self.rect.right - 10 and \
             player_rect.bottom > self.rect.top and player_rect.top < self.rect.bottom:
            player_rect.left = self.rect.right
            velX = 0
            hittingWall = True
            wallSide = 1  # right wall

        return player_rect.x, player_rect.y, velX, velY, hittingWall, groundY, wallSide
