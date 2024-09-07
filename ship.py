import pygame
from pygame.sprite import Sprite

class Ship(Sprite): # Импортировали Sprite, объявили о наследовании Ship от Sprite
    """Класс для управлением кораблем."""
    def __init__(self, ai_settings, screen):
        """Инициализирует корабль и задает его начальную позицию."""
        super(Ship, self).__init__() # Вызываем super() в начале __init__()

        self.screen = screen
        # Добавляем параметр,чтобы для корабля была доступна величина его сорости
        # Преобразуем в атрибут для использ. в update()
        self.ai_settings = ai_settings
    

        #Загружает изображение корабля и получение прямоугольник.
        self.image = pygame.image.load('images_ship/ship.png')
        #self.image = pygame.image.load('images_ship/ship0.webp')
        self.rect = self.image.get_rect()
        self.screen_rect = screen.get_rect()
        # Каждый новый корабль появляется: 
        # По оси Х - в центре.
        self.rect.centerx = self.screen_rect.centerx
        # Низ корабля равен низу экрана.
        #self.rect.bottom = self.screen_rect.bottom
        
        # По оси У - высота экрана минус высота корабля и минус 40 пикселей. 
        # Корабль появляется с низу, немного отступив от края.
        self.rect.y = self.ai_settings.screen_height - self.rect.height - 40
        #self.rect.y = ai_settings.screen_height - self.rect.height - 50
        

        # Сохранение вещественной координаты центра корабля.
        # float преобразует значения self.rect.centerx в вещественный формат
        self.center = float(self.rect.centerx)

        # Флаги перемещения.
        self.moving_right = False
        self.moving_left = False

    def update(self):
        """Обновляет позицию корабля с учетом флага."""
        # Инициализирует нажатия клавиш из game_functions.py
        # При нажатии клавиши присваивается  значение True, при отпускании False
        
        # Код - корабль уходит за границы экрана.
        #if self.moving_right:
            #self.rect.centerx += 1 обновление с учетом увеличения скорости ниже
            # Обновляется атрибут center, не rect
            #self.center += self.ai_settings.ship_speed_factor
        # Используем if вместо elif, чтобы про нажатии  обеих клавиш атрибут 
        # rect.centerx сначала увеличивался, а потом уменьшался.(корабль остановится)
        #if self.moving_left:
            #self.rect.centerx -=1
            #self.center -= self.ai_settings.ship_speed_factor

        # Обновление атрибута center, не rect. Полностью переписали код выше.
        # Код проверяет позицию корабля перед изменением занчения self.center.
        # self.rect.right возвращает координату х  правого края прямоугольника корабля.
        # Если значение меньше значения, возвращаемого sef.screen_rect.right,
        # значит, корабль ущу не достиг правого края экрана. то ж е само отн. к лев.
        if self.moving_right and self.rect.right<self.screen_rect.right:
            self.center += self.ai_settings.ship_speed_factor
        if self.moving_left and self.rect.left>0:
            self.center -= self.ai_settings.ship_speed_factor
        
        # Обновление атрибута rect на основании self.center
        self.rect.centerx = self.center

    def blitme(self):
        """Рисует корабль в текущей позиции."""
        self.screen.blit(self.image, self.rect)

    def center_ship(self):
        """Размещает корабль в центре нижней стороны."""
        self.center = self.screen_rect.centerx