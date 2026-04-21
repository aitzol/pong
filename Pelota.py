import pygame
from Settings import Settings
import random

settings = Settings()

class Pelota(pygame.sprite.Sprite):

    def __init__(self):
        pygame.sprite.Sprite.__init__(self)
        self.image = pygame.image.load("images/Ball.png").convert_alpha()
        self.rect = self.image.get_rect()
        self.rect.centerx = Settings.DISPLAY['MAX_WIDTH'] / 2
        self.rect.centery = Settings.DISPLAY['MAX_HEIGHT'] / 2
        self.speed = [3 + random.randint(-1,1), 3 + random.randint(-1,1)]
        self.count_collisions = 0

    def update(self):
        """
        Returns -1 if left border crossed
                 1 if right border crossed
                 0 if no border is crossed
        
        :param self: Description
        """
        if self.rect.left < 0:
            return settings.CROSS_BORDERS.get("LEFT")
        if self.rect.right > settings.DISPLAY.get("MAX_WIDTH"):
            return settings.CROSS_BORDERS.get("RIGHT")
        if self.rect.top < 0 or self.rect.bottom > settings.DISPLAY.get("MAX_HEIGHT"):
            self.speed[1] = -self.speed[1]
        self.rect.move_ip((self.speed[0], self.speed[1]))
        return 0
    
    def reset(self):
        self.rect.centerx = Settings.DISPLAY['MAX_WIDTH'] / 2
        self.rect.centery = Settings.DISPLAY['MAX_HEIGHT'] / 2
        self.speed = [random.randint(-3,3), random.randint(-3,3)]
        self.count_collisions = 0
        
    def collision(self, obj):
        if self.rect.colliderect(obj.rect):
            self.count_collisions += 1
            if self.count_collisions % 10 == 0:
                self.speed[0] = -(self.speed[0] + self.speed[0]+self.count_collisions/10)
            else:
                self.speed[0] = -self.speed[0]