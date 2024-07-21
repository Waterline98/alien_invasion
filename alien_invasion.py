import pygame

from pygame.sprite import Group
from settings import Settings 
from ship import Ship
from alien import Alien 
import game_functions as gf


def run_game():
    """Инициализирует игру и создает игровые ресурсы."""
    pygame.init()
    # Создаем экземпляр Settings и сохраняем в  self.settings после вызова pygame.init()
    ai_settings = Settings()

    screen = pygame.display.set_mode(
        (ai_settings.screen_width, ai_settings.screen_height))
    pygame.display.set_caption("Alien Invasion")

    #icon = pygame.image.load('icons/icon3.webp')
    #pygame.display.set_icon(icon)
    pygame.display.set_icon(pygame.image.load('icons/icon3.webp'))

    # Создание экземпляра корабля, группы пуль и группы пришельцев.
    ship = Ship(ai_settings, screen)
    # Создание группы для хранения пуль.
    bullets = Group()
    # Создание  экземпляра пришельца.
    #alien = Alien(ai_settings, screen)
    # Создание группы для хранения пришельцев.
    aliens = Group()

    # Создание флота пришельцев.
    gf.create_fleet(ai_settings, screen, ship, aliens)


    """Запуск основного цикла игры."""
    while True:
        # Добавляем метод update(), чтобы при каждом проходе цикла вызывался метод корабля.
        gf.check_events(ai_settings, screen, ship, bullets)
        ship.update()
        gf.update_bullets(bullets)
        gf.update_screen(ai_settings, screen, ship, aliens, bullets)
        # Основной цикл игры: 
        # 1)Проверяет ввод, полученный от игрока. 
        # 2) Обновляет козицию корабля. 
        # 3) Обн. кол-во всех выпущенных пуль. 
        # 4) Обн. позиции игровых элементов и выводит новый экран.



run_game()    






