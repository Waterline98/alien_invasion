import pygame

from pygame.sprite import Sprite

class Alien(Sprite):
    """Класс, представляющий одного пришельца."""
    def __init__(self, ai_settings, screen):
        """Инициализирует пришельца и задает его начальную позицию."""
        super(Alien, self).__init__()
        self.screen = screen
        self.ai_settings = ai_settings
        # Загрузка изображения пришельца и назначение атрибута rect.
        self.image = pygame.image.load('images_alien_ship/as.png')
        self.rect = self.image.get_rect()

        #self.image_2 = pygame.image.load('images_alien_ship/as2.png')

        # Каждый новый пришелец появляется в левом верхнем углу экрана.
        # При этом слева от него доб. интервал, равный ширине приш., 
        # а над ним - интервал, равный высоте.
        self.rect.x = self.rect.width
        self.rect.y = self.rect.height
        # Сохранение точной позиции пришельца.
        self.x = float(self.rect.x)

    def blitme(self):
        """Выводит пришельца в текущем положении."""
        self.screen.blit(self.image, self.rect)

