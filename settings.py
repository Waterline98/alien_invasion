import pygame

class Settings():
    """Класс для хранения всех настроек игры Alien Invasion."""
    def __init__(self):
        """Инициализирует настройки игры."""
        # Параметры экраны
        self.screen_width = 1500
        self.screen_height = 800
        # Экран сплошной фон определенного цвета.
        self.bg_color = (0, 0, 0)

        # Экран с определенной картинкой. 
        # Добавляем изменения в game_functions.py в def update_screen() 
        #self.fon = pygame.image.load('images_space/space2.webp') # 1500x800
        self.fon = pygame.image.load('images_space/space.webp') # 1500x800

        # Настройки корабля.
        #self.ship_speed_factor = 5 перенесен в initialize_dynamic_settings()
        # кол-во доступных кораблей
        self.ship_limit = 2

        # Параметры пули.
        #self.bullet_speed_factor = 5 #перенесен в initialize_dynamic_settings()
        self.bullet_width = 3
        self.bullet_height = 10
        self.bullet_color = (255, 255, 0)
        # Макс. допуст. кол-во пуль
        self.bullets_allowed = 10

        # Настройка флота пришельцев.
        #self.alien_speed_factor = 1 перенесен в initialize_dynamic_settings()
        # Снижение флота пришельцев
        self.fleet_drop_speed = 10
        # fleet_direction = 1  обозначает движение вправо; а -1 влево.
        #self.fleet_direction = 1 перенесен в initialize_dynamic_settings() 
        
        # Темп ускорения игры.
        self.speedup_scale = 1.1
        # Темп роста стоимости пришельцев.
        self.score_scale = 1.5

        # Вызов, инициал. значения атрибутов, которые должны изменятся в ходе игры.
        self.initialize_dynamic_settings()

    def initialize_dynamic_settings(self):
        """Инициализирует настройки, изменяющиеся в ходе игры."""
        self.ship_speed_factor = 1.5
        self.bullet_speed_factor = 3
        self.alien_speed_factor = 1
        # fleet_direction = 1 обозначает движение вправо; а -1 влево.
        self.fleet_direction = 1
        # Подсчет очков
        self.alien_points = 3

    def increase_speed(self):
        """Увеличивает настройки скорости."""
        self.ship_speed_factor *= self.speedup_scale
        self.bullet_speed_factor *= self.speedup_scale
        self.alien_speed_factor *= self.speedup_scale
        # int() для того чтобы счет возрастал на целое кол-во очков.
        self.alien_points = int(self.alien_points * self.score_scale)
        #print(self.alien_points)








