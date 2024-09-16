import sys

from time import sleep

import pygame

from bullet import Bullet
from alien import Alien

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
def check_keydown_events(event, ai_settings,screen, stats, ship, aliens, bullets):
        """Реагирует на нажатие клавиш."""
        if event.key == pygame.K_RIGHT:
                ship.moving_right = True
        elif event.key == pygame.K_LEFT:
                ship.moving_left = True
        elif event.key == pygame.K_SPACE:
                fire_bullet(ai_settings, screen, ship, bullets)
        elif event.key == pygame.K_q:
                sys.exit()
        # При нажатии клавиши "р" игра запускается заново.Если игра не активна.
        elif event.key == pygame.K_p:
                if not stats.game_active:
                        start_game(ai_settings, screen, stats, ship, aliens, bullets)

#def check_keyup_events(event, ship):
def check_keyup_events(event, ship,ai_settings, screen, bullets):      
        """Реагирует на отпускание клавиш."""
        if event.key == pygame.K_RIGHT:
                ship.moving_right = False
        elif event.key == pygame.K_LEFT:
                ship.moving_left = False
        elif event.key == pygame.K_SPACE:
                fire_bullet(ai_settings, screen, ship, bullets)

def check_events(ai_settings, screen, stats, sb, play_button, ship, aliens, bullets): 
        """Обрабатывает нажатия клавиш и события мыши."""
        for event in pygame.event.get():
                if event.type == pygame.QUIT:
                        sys.exit()
                elif event.type == pygame.KEYDOWN:
                        check_keydown_events(event, ai_settings,screen, stats, ship, aliens, bullets)
                elif event.type == pygame.KEYUP:
                        #check_keyup_events(event, ship)
                        check_keyup_events(event, ship, ai_settings, screen, bullets) 
                elif event.type == pygame.KEYDOWN:
                        check_keydown_events(event, ai_settings,screen, stats, ship, aliens, bullets)
                # Обновленное определение check_events() получает параметр stats и play_button. 
                # Параметр stats будет исп. для обращения в флагу game_active, 
                # а play_button - для проверки того, была ли нажата кнопка Play.

# Pygame обнаруж. событие MOUSEBUTTONDOWN, когда игрок щелкает в любой точке экрана. 
# Для того, чтобы игра реагировала только на щелчки кнопки Play - мы будем исп. 
# метод pygame.mouse.get_pos(), который возвращает  кортеж с координатами Х и У точки щелчка. 
# Эти значения передаются функции check_play_button(), которая использует метод collidepoint() 
# для проверки того, находится ли точка щелчка в пределах области, определяемой прям.кнопки Play. 
# Если точка находится в пределах кнопки, флаг game_active 
# переводится в состоянии True, и игра начинается.
                elif event.type == pygame.MOUSEBUTTONDOWN:
                        mouse_x, mouse_y = pygame.mouse.get_pos()
                        check_play_button(ai_settings, screen, stats, sb, play_button,
                                           ship, aliens, bullets, mouse_x, mouse_y) 

def start_game(ai_settings, screen, stats, sb, ship, aliens, bullets): 
        """Запускает новую игру при нажатии кнопки Play."""
        # Указатель мыши скрывается. 
        # Вызов set_visible() со значением False приказ. 
        # Python скрыть указатель, когда он находится над окном игры. 
        # Незабыть вернуть указатель мыши когда игра будет не активной см. строку 309
        pygame.mouse.set_visible(False)
        # Сброс игровой статистики.
        stats.reset_stats()
        stats.game_active = True

        # Рефакторинг кода. см метод prep_image()
        # # Сброс изображений счетов и уровня.               
        # sb.prep_score()
        # sb.prep_high_score()
        # sb.prep_level()
        # # Отрисовка кораблей оставвшихся у игрока.
        # sb.prep_ships()

        # Вывод изображений Счета, Рекорда, Уровень, Кол-во ост. корабл.
        sb.prep_images()

        # Очистка списков пришельцев и пуль.
        aliens.empty()
        bullets.empty()

        # Сброс настроек скорости на 1 уровень.
        ai_settings.initialize_dynamic_settings()

        # Создание нового флота и размещение кораблей в центре.
        create_fleet(ai_settings, screen, ship, aliens)
        ship.center_ship()

def check_play_button(ai_settings, screen, stats, sb, play_button, 
                      ship, aliens, bullets, mouse_x, mouse_y):
        """Запускает новую игру при нажатии кнопки Play."""
        # Флаг button_clicked содержит знач. True или False. 
        # Игра перезапускается только если польз. нажал кнопку Play, 
        # игра не активна в данный момент.
        button_clicked = play_button.rect.collidepoint(mouse_x, mouse_y)
        if button_clicked and not stats.game_active:
                # Сброс игровой статистики.
                start_game(ai_settings, screen, stats, sb, ship, aliens, bullets)

# Рефакторинг кода ниже. Перенесен в функцию start_game()
        # # притянут класс Button, прямоуг, и метод который проверяет, 
        # # что щелчек в этом прямоугольнике - запускает новую игру при нажатии кнопки Play
        # #if play_button.rect.collidepoint(mouse_x, mouse_y):
        #         # Указатель мыши скрывается. 
        #         # Вызов set_visible() со значением False приказ. 
        #         # Python скрыть указатель, когда он находится над окном игры. 
        #         # Незабыть вернуть указатель мыши когда игра будет не активной см. строку 309
        #         pygame.mouse.set_visible(False)
        #         # Сброс игровой статистики.
        #         stats.reset_stats()
        #         stats.game_active = True
        #         # Очистка списков пришельцев и пуль.
        #         aliens.empty()
        #         bullets.empty()

        #         # Создание нового флота и размещение кораблей в центре.
        #         create_fleet(ai_settings, screen, ship, aliens)
        #         ship.center_ship()



def update_screen(ai_settings, screen, stats, sb, ship, aliens, 
                  bullets, play_button):
        """Обновляет изображения на экране и отображает новый экран."""
        #screen.fill(ai_settings.bg_color)
        screen.blit(ai_settings.fon,(0,0))

        #Все пули ваводятся позади изображений корабля и пришельцев.
        for bullet in bullets.sprites():
                bullet.draw_bullet()

        ship.blitme()
        
        # Пришелец выводится после прорисовки корабля и пуль. 
        # Приш. будут нах. на верхнем "слое" экрана.
        #alien.blitme()

        # Вызываем метод draw() лдя группы, Pygame автомат. выводит 
        # каждый элемент  группы в позиции, определ. его атрибутом rect.
        # Вызов ниже рисует каждого приш. в группе на экране.
        aliens.draw(screen)

        # Вывод счета.
        sb.show_score()
        
        # Кнопка Play отображается в том случае, если игра неактивна.
        # Чтобы кнопка Play не закрывалась другими элементами экрана, 
        # мы отображаем ее после всех остальных игровых элементов, 
        # но перед переключением на новый экран. 
        if not stats.game_active:
                play_button.draw_button()
                
        # Отображение последнего прорисованного экрана.
        pygame.display.flip()

# def update_bullets(ai_settings, screen, ship, aliens, bullets):
#         """Обновляет позиции пуль и уничтожает старые пули."""
#          # Обновление позиций пуль.
#         bullets.update()

#         # Удаление  пуль, вышедших за край экрана.
#         for bullet in bullets.copy():
#                 if bullet.rect.bottom <= 0:
#                         bullets.remove(bullet)
#                 # Выводит количество пуль отображенных на экране в 
#                 # терминальном окне. 
#                 #print(len(bullets)) 
#         # Проверка попаданий в пришельцев.
#         # Когда пуля попадает в приш., програм. должна цзнать об этом. 
#         # Для этого мы будем проверять коллизии сразу же после обновления позиции пули.
#         # При обнаружении попадиния удалить пулю и пришельца.
#         collisions = pygame.sprite.groupcollide(bullets, aliens, True, True)
#         # Строка выше сначала перебирает все пули в группе bullets, 
#         # а затем перебирает всех приш. в группе aliens.
#         # Каждый раз, когда между прям.угол. пули и приш. обнар. перекрытие, 
#         # groupcollide() добавляет пару "ключ-значение" в возвращаемый словарь.
#         # Два аргумента True сообщ. Pygame, нужно ли удалять столкнувшиеся объукты: пулю и приш.
#         # (чтобы созд. сверх мощн. пулю, можно передать первый аргумент False, а второй True.
#         # Приш. в которых попадает пуля, будут исчезать, но все пули будут оставаться активными до верх. экрана)

#         if len(aliens) == 0: # Программа проверяет пуста ли группа aliens
#                 # Уничтожение существующих пуль и создание нового флота.
#                 bullets.empty() # Если группа aliens пуста, 
#                 #все сущ. пули удал. методом empty(), который удаляет все сущ. спрайты из группы.
#                 create_fleet(ai_settings, screen, ship, aliens) #этот вызов заполняет экран приш.

# Рефакторинг функции update_bullets()
def update_bullets(ai_settings, screen, stats, sb, ship, aliens, bullets):
        """Обновляет позиции пуль и уничтожает старые пули."""
         # Обновление позиций пуль.
        bullets.update()

        # Уничтожение исчезнувших пуль. (вышедших за край экрана)
        for bullet in bullets.copy():
                if bullet.rect.bottom <= 0:
                        bullets.remove(bullet)
                        check_bullet_alien_collisions(ai_settings, screen, stats, sb, ship, aliens, bullets)

def check_bullet_alien_collisions(ai_settings, screen, stats, sb, ship, aliens, bullets):
        """Обработка коллизий пуль с пришельцами."""
        # Удаление пуль и пришельцев, участвующих в коллизиях.
        collisions = pygame.sprite.groupcollide(bullets, aliens, True, True)
        # При попадании пули в приш. Pygame возвр. словарь collisions. 
        # Прогр. пров.сущ. ли словарь, и если сущ. - очки приш. доб. в счет.
        if collisions:
                # Словарь collisions определен, прогр. перебирает все значения в словаре collisions. 
                # (каждое значение предст. собой список приш.  в которых попала одна пуля) 
                # Стоимость каждого приш. умнож. на кол-во приш. в списке, результ. приб. к текущ. счету.
                for aliens in collisions.values():
                        stats.score += ai_settings.alien_points * len(aliens)
                # Вызов создает новое изобр. для обновл. счета.
                sb.prep_score()
                check_high_score(stats, sb)
        
        if len(aliens) == 0:
                # Если весь флот уничтожен, начинается следующий уровень.
                # Уничтожение сущ. пуль, повышение скорости, создание нового флота.
                bullets.empty()
                ai_settings.increase_speed()

                # Увеличение уровня.
                stats.level += 1
                sb.prep_level()

                create_fleet(ai_settings, screen, ship, aliens)

def fire_bullet(ai_settings, screen, ship, bullets):
        """Выпускает пулю, если максимум еще не достигнут."""
        # Создание новой пули и включение ее в группу bullets. 
         # Если значение len(bullets)меньше задается переменной 
         # bullets_allowed = 5, создается новая пуля.
        if len(bullets) < ai_settings.bullets_allowed:
                new_bullet = Bullet(ai_settings, screen, ship)
                bullets.add(new_bullet)

# def create_fleet(ai_settings, screen, aliens):
#         """Создает флот пришельцев."""
#         #Создание приш. и вычисление ко-ва приш. в ряду.
#         # Интервал между соседними приш. равен одной ширине приш. 

#         # Создаем переменную для вычисления ширины и высоты одного приш.
#         alien = Alien(ai_settings, screen)
#         # Ширина приш. опред.  по его атрибуту rect
#         alien_width = alien.rect.width
#         # Вычисляется горизонтальлное пространств и кол-во приш., которые  поместятся.
#         available_space_x = ai_settings.screen_width - 2*alien_width
#         # Используем int(), чтобы вычисленное кол-во  приш. было целым.
#         # функция  range() должна получать целое число.
#         # функция int() отсекает дробную часть и округляет в меньш. сторону.
#         number_aliens_x  = int(available_space_x/(2*alien_width))

#         # Создание первого ряда приш.
#         # Создается цикл от 0 до (кол-ва создаваемых приш.)
#         for alien_number in range(number_aliens_x):
#                 # Создание приш. и размещение его в ряду.
#                 # Создаем нового приш.
#                 alien = Alien(ai_settings, screen)
#                 # Задается его координата  х для размещения его в ряду.
#                 # Каждый приш. сдвигается вправо на одну  ширину от левого поля.
#                 # Затем ширина приш. умнож. на 2, чтобы учесть полное пространство, 
#                 # выделен. для одного приш., включая пустой интервал справа, 
#                 # а полученная величина умножается на позицию приш. в ряду.
#                 alien.x = alien_width + 2*alien_width*alien_number
#                 alien.rect.x = alien.x
#                 # Новый приш. доб. в группу aliens
#                 aliens.add(alien)

# Рефакторинг create_fleet() добавляем две функции get_number_aliens_x and create_alien
def get_number_aliens_x(ai_settings, alien_width):
        """Вычисляет количество пришeльцев в ряду."""
        available_space_x = ai_settings.screen_width - 2*alien_width
        number_aliens_x = int(available_space_x / (2*alien_width))
        return number_aliens_x

def get_number_rows(ai_settings, ship_height, alien_height):
        """Определяет количество рядов, помещающихся на экране."""
        available_space_y = (ai_settings.screen_height -
                             (3*alien_height) - ship_height)
        number_rows = int(available_space_y / (2*alien_height))
        return number_rows

def create_alien(ai_settings, screen, aliens, alien_number, row_number):
        """Создает пришельца и размещает его в ряду."""
        alien = Alien(ai_settings, screen)
        alien_width = alien.rect.width
        alien.x = alien_width + 2 * alien_width*alien_number
        alien.rect.x = alien.x
        # Чтобы создать неск. строк, исп. два вложенных цикла: внешн и внутрен.
        # Внутренний цикл создает один ряд приш.
        # Внешний цикл считает от 0 до количества рядов.
        # Python исп. код создания одного ряда и повторяет его number_rows раз.
        # Определению create_alien() необходим параметр с номером ряда.
        # Меняем координату у пришельца.
        alien.rect.y = alien.rect.height + 2*alien.rect.height*row_number
        aliens.add(alien)

def create_fleet(ai_settings, screen, ship, aliens):
        """Создает флот пришельцев."""
        # Создание пришельца и вычисление кол-ва пришельцев в ряду. 
        alien = Alien(ai_settings, screen)
        number_aliens_x = get_number_aliens_x(ai_settings, alien.rect.width)
        number_rows = get_number_rows(ai_settings, ship.rect.height,
                                      alien.rect.height)
        # Создание флота пришельцев.
        for row_number in range(number_rows):
                # Создание первого ряда пришельцев.
                for alien_number in range(number_aliens_x):
                        # Вызов create_alien() передает аргумент с номером ряда,
                        # чтобы каждый ряд нах. на экране ниже предыдущих.
                        create_alien(ai_settings, screen, aliens, 
                                     alien_number, row_number)



def check_fleet_edges(ai_settings, aliens):
        """Реагирует на достижение пришельцем края экрана."""
        for alien in aliens.sprites():
                if alien.check_edges():
                        change_fleet_direction(ai_settings, aliens)
                        break

def change_fleet_direction(ai_settings, aliens):
        """Опускает весь флот и меняет направление флота."""
        for alien in aliens.sprites():
                alien.rect.y += ai_settings.fleet_drop_speed
        ai_settings.fleet_direction *= -1

def ship_hit(ai_settings, screen, stats, sb, ship, aliens, bullets):
        """Обрабатывает столкновения корабля с пришельцем."""
        if stats.ships_left > 0:
                # Уменьшение ships_left.
                stats.ships_left -= 1
                # Обновление игровой информации.(о кол-ве кораблей у игрока)
                sb.prep_ships()
                # Очистка списков пришельцев и пуль.
                aliens.empty()
                bullets.empty()
                # Создание нового флота и размещение корабля в центре.
                create_fleet(ai_settings, screen, ship, aliens)
                ship.center_ship()
                # Пауза.
                sleep(0.5)
        else:
                stats.game_active = False
                # Когда игра стан. неактивной указатель мыши появляется
                pygame.mouse.set_visible(True)

def check_aliens_bottom(ai_settings, screen, stats, sb, ship, aliens, bullets):           
#def check_aliens_bottom(ai_settings, screen, ship, aliens, bullets):
        """Проверяет, добрались ли пришельцы до нижнего края экрана."""
        screen_rect = screen.get_rect()
        for alien in aliens.sprites():
                if alien.rect.bottom >= screen_rect.bottom:
                        # Проиходит то же, что при столкновении с кораблем.
                        ship_hit(ai_settings, screen, stats, sb, ship, aliens, bullets)
                        #ship_hit(ai_settings, screen, ship, aliens, bullets)
                        break

def update_aliens(ai_settings, screen, stats, sb, ship, aliens, bullets):
#def update_aliens(ai_settings, ship, aliens):
        """
        Проверяет, достиг ли флот  края экрана,
        после чего обновляет позиции всех пришельцев во флоте.
        Проверка коллизий "Пришелец-корабль"
        """
        check_fleet_edges(ai_settings, aliens)

        # Исп. метод update() для группы aliens, 
        # что приводит к автомат. вызову метода update() каждого приш. 
        aliens.update()

        # Обнаружение колиизий пришельцев с кораблем. 
        # Чтобы мы могли правильн обработать столкновения с пришельцами. 
        # Коллизии "пришелец-корабль" проверяются немедленно 
        # после обновления позиции каждого пришельца.

        # Проверка коллизий "пришелец-корабль".
        if pygame.sprite.spritecollideany(ship, aliens):
                #print("Ship hit!!!")
                ship_hit(ai_settings, screen, stats, sb, ship, aliens, bullets)
                #ship_hit(ai_settings, ship, aliens)
                
        # Метод spritecollideany() получает два аргуметна: спрайт и группу. 
        # Метод пытается найти любой элемент группы, вступающий в коллизию со спрайтом, 
        # и остнавливает цикл по группе сразу же после обнаружения столкнувшегося элемента. 
        # В данном случае он перебирает группу aliens и 
        # возвращает первого пришельца, столкнувшегося с кораблем. 

        # Если не одна коллизия не обнаружена, spritecollideany() возвращает None, 
        # и блок if не выполняется. Если же будет обнаружен пршелец, 
        # столкнувшиися с кораблем, метод возвр. этого приш. и вып. блок if.

        # Проверка пришельцев, добравшихся до нижнего края экрана.
        check_aliens_bottom(ai_settings, screen, stats, sb, ship, aliens, bullets)
        #check_aliens_bottom(ai_settings, ship, aliens)
        
def check_high_score(stats, sb):
        """Проверяет, появился ли новый рекорд."""
        if stats.score > stats.high_score:
                stats.high_score = stats.score
                sb.prep_high_score()
                # Запись рекорда в файл  high_score.json
                stats.write_high_score_users()
        # Функция check_high_score() должна вызываться при каждом попадании в 
        # пришельца после обновл. счета в check_bullet_alien_collisions()





