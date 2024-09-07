import pygame

from pygame.sprite import Group
from settings import Settings
from game_stats import GameStats 
from ship import Ship
from alien import Alien 
from button import Button 
import game_functions as gf
from scoreboard import Scoreboard 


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
    #pygame.display.set_icon(pygame.image.load('icons/icon.png'))
    #pygame.display.set_icon(pygame.image.load('icons/icon3.webp'))
    pygame.display.set_icon(pygame.image.load('icons/icon.jpg'))

    # Создание кнопки Play.
    # Прогр. импорт. класс Button и создает экземпл. play_button, 
    # после чего передает play_button функцию update_screen(), 
    # чтобы кнопка появлялась при обновлении экрана.
    play_button = Button(ai_settings, screen, "Play")

    # Создание экземпляра для хранения игровой статистики.
    stats = GameStats(ai_settings)

    # Создание экземпляра для табло со счетом.
    sb = Scoreboard(ai_settings, screen, stats)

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
        gf.check_events(ai_settings, screen, stats, sb, play_button, ship, aliens, bullets)# Удален аргумент sb
        if stats.game_active:
            ship.update()
            gf.update_bullets(ai_settings, screen, stats, sb, ship, aliens, bullets)
            gf.update_aliens(ai_settings, stats, screen, ship, aliens, bullets)
            #gf.update_aliens(ai_settings, ship, aliens)
        gf.update_screen(ai_settings, screen, stats, sb, ship, aliens, bullets, 
                         play_button)
        # Основной цикл игры: 
        # Проверяет ввод, полученный от игрока. 
        # Обновляет козицию корабля. 
        # Обн. кол-во всех выпущенных пуль. 
        # Обн. поз. корабл. приш. Позиции кораблей обновл после обновл пуль
        # Обн. позиции игровых элементов и выводит новый экран.

  

run_game()    

# Коллизия - это перекрытия игровых элементов. 
# для выявления коллизий используется метод sprite.groupcollide()
# этот метод сравнивает прям.угол rect каждой пули с прям.угол rect
# каждого пришельца и возвращает словарь с пулями и пришельцами,
# между которыми обнаружены коллизии. Каждый ключ в словаре это пуля, 
# а ассоциированное с ним значение - пришелец, в которого попала пуля.
# реализация: см. game_functions.py функция update_bullets()


# https://it.wikireading.ru/hnHBWKm4P5
# 

 