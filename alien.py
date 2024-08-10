import pygame

from pygame.sprite import Sprite

class Alien(Sprite):
    """Класс, представляющий корабль одного пришельца."""
    def __init__(self, ai_settings, screen):
        """Инициализирует пришельца и задает его начальную позицию."""
        super(Alien, self).__init__()
        self.screen = screen
        self.ai_settings = ai_settings
        # Загрузка изображения пришельца и назначение атрибута rect.
        #self.image = pygame.image.load('images_alien_ship/as.png')
        self.image = pygame.image.load('images_alien_ship/alien_ship.png')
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

    

    def check_edges(self):
        """Возвращает True, если приш. находится у края экрана."""
        screen_rect = self.screen.get_rect()
        if self.rect.right >= screen_rect.right:
                return True
        elif self.rect.left <= 0:
                return True
        
    
    def update(self):
    
        # """Перемещает корабли пришельцев вправо."""
        # # При каждом обновлении поз. приш. мы смеещаем его на величину, 
        # # хран. в alien_speed_factor. Точная поз. приш. хран. в атрибуте self.x, 
        # # который может принимать вещественные значения. 
        # # Затем self.x исп. для обновл. поз. прямоугольника приш.
        # self.x += self.ai_settings.alien_speed_factor
        # self.rect.x = self.x
        """Перемещает корабли пришельцев влево и вправо."""
        # Изменения в методе update(). 
        # Скорость приш. умножается на значение fleet_direction. 
        # Если занчение fleet_direction равно 1, 
        # то значение alien_speed_factor прибавляется к текущей поз. приш.. 
        # Если значение fleet_direction равно -1, то значение вычитается 
        # из позиции приш.(который премещ.влево)
        self.x += (self.ai_settings.alien_speed_factor*
                    self.ai_settings.fleet_direction)
        self.rect.x = self.x