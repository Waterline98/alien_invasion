import sys

import pygame

from bullet import Bullet

# def check_events(ship):        
#     """Обрабатывает нажатия клавиш и события мыши."""
#     for event in pygame.event.get():
#         if event.type == pygame.QUIT:
#             sys.exit()
#         elif event.type == pygame.KEYDOWN:
#              # Перемещение корабля вправо и влево.
#              # Вместо изменения позиции программа присваивает moving_right значение True.
#              if event.key == pygame.K_RIGHT:
#                   ship.moving_right = True
#              elif event.key == pygame.K_LEFT:
#                   ship.moving_left = True

#         # Непрерывное перемещение корабля вправо и влево. 
#         # При отпускании клавиши прогр. присваивает moving_right значение False         
#         elif event.type == pygame.KEYUP:
#             if event.key == pygame.K_RIGHT:
#                 ship.moving_right = False
#             elif event.key == pygame.K_LEFT:
#                  ship.moving_left = False 

# Рефакторинг check_events(). Выделяем две функции KEYDOWN  и KEYUP             
def check_keydown_events(event, ai_settings,screen, ship, bullets):
        """Реагирует на нажатие клавиш."""
        if event.key == pygame.K_RIGHT:
                ship.moving_right = True
        elif event.key == pygame.K_LEFT:
                ship.moving_left = True
        elif event.key == pygame.K_SPACE:
                fire_bullet(ai_settings, screen, ship, bullets)
        elif event.key == pygame.K_q:
                sys.exit()

                


def check_keyup_events(event, ship):
        """Реагирует на отпускание клавиш."""
        if event.key == pygame.K_RIGHT:
                ship.moving_right = False
        elif event.key == pygame.K_LEFT:
                ship.moving_left = False

def check_events(ai_settings, screen, ship, bullets):
        """Обрабатывает нажатия клавиш и события мыши."""
        for event in pygame.event.get():
                if event.type == pygame.QUIT:
                        sys.exit()
                elif event.type == pygame.KEYDOWN:
                        check_keydown_events(event, ai_settings, screen, ship, bullets)
                elif event.type == pygame.KEYUP:
                        check_keyup_events(event, ship)
                elif event.type == pygame.KEYDOWN:
                        check_keydown_events(event, ai_settings, screen, ship, bullets)

def update_screen(ai_settings, screen, ship, bullets):
        """Обновляет изображения на экране и отображает новый экран."""
        screen.fill(ai_settings.bg_color)

        #Все пули ваводятся позади изображений корабля и проишельцев.
        for bullet in bullets.sprites():
                bullet.draw_bullet()

        ship.blitme()

        
                

        #Отображение последнего прорисованного экрана.
        pygame.display.flip()

def update_bullets(bullets):
        """Обновляет позиции пуль и уничтожает старые пули."""
         # Обновление позиций пуль.
        bullets.update()

        # Удаление  пуль, вышедших за край экрана.
        for bullet in bullets.copy():
                if bullet.rect.bottom <= 0:
                        bullets.remove(bullet)
                # Выводит количество пуль отображенных на экране в 
                # терминальном окне. 
                #print(len(bullets))             

def fire_bullet(ai_settings, screen, ship, bullets):
        """Выпускает пулю, если максимум еще не достигнут."""
        # Создание новой пули и включение ее в группу bullets. 
         # Если значение len(bullets)меньше задается переменной 
         # bullets_allowed = 5, создается новая пуля.
        if len(bullets) < ai_settings.bullets_allowed:
                new_bullet = Bullet(ai_settings, screen, ship)
                bullets.add(new_bullet)




