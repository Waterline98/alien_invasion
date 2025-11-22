import pygame

from pygame.sprite import Sprite

class Bullet(Sprite):
    """Класс для управления пулями, выпущенными кораблем."""
    def __init__(self, ai_settings, screen, ship):
        """Создает объект пули в текущуй позиции корабля."""
        # Реализация наследования. синтаксис Python2.7. 
        # В Python 3 можно  записать так super().__init__().
        super(Bullet, self).__init__()
        self.screen = screen
        # Создание пули в позиции (0,0) и назначение правильной позиции.
        self.rect = pygame.Rect(0,0,ai_settings.bullet_width,
                                ai_settings.bullet_height)
        # Атрибуту centerx пули присваивается значение rect.centerx корабля
        self.rect.centerx = ship.rect.centerx
        # Верхний край пули совмещается с верхним краем прямоугл. корабля.
        self.rect.top = ship.rect.top

        # Позиция пули хранится в вещественном формате.Для внесения более точных изменеений в скорости пули.
        self.y = float(self.rect.y)

        self.color = ai_settings.bullet_color
        self.speed_factor = ai_settings.bullet_speed_factor



    def update(self):
        """Перемещает пулю вверх по крану."""
        # Обновление позиции пули в вещественном формате.
        self.y -= self.speed_factor

        # Обновление позиции прямоугольника.
        self.rect.y = self.y



    def draw_bullet(self):
        """Вывод пули на экран."""
        pygame.draw.rect(self.screen, self.color, self.rect)
        







