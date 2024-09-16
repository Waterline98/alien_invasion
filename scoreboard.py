import pygame.font
from pygame.sprite import Group # Мы собираемся создать группу кораблей.
from ship import Ship


class Scoreboard():
    """Класс для вывода игровой информации."""
    def __init__(self, ai_settings, screen, stats):
        """Инициализирует атрибуты подсчета очков."""
        self.screen = screen
        self.screen_rect = screen.get_rect()
        self.ai_settings = ai_settings
        self.stats = stats

        # Настройки шрифта для вывода счета.
        self.text_color = (255, 255, 255)
        # Создается экземпляр объекта шрифта.
        self.font = pygame.font.SysFont(None, 48)

        # Рефакторинг. см метод prep_images(self):
        # # Счет игрока. Подготовка исходного изображения. Преобразует выводимый текст в изобр.
        # self.prep_score()
        # # Рекорд.
        # self.prep_high_score()
        # # Уровень.
        # self.prep_level()
        # # Количество оставшихся кораблей у игрока. (вызывается после prep_level)
        # self.prep_ships()
        self.prep_images()

    def prep_score(self):
        """Преобразует текущий счет в графическое изображение."""
        # Добавление нового функционала. В код ниже добавленно round() and format()
        # Преобразует числовое значение stats.score в строку. 
        #score_str = str(self.stats.score) 

        # Функция round() округляет дробные числа до заданного кол-ва знаков, 
        # переданного во втором аргументе. Но если во втором аргументе передается 
        # отрицательное число, round() округляет значения до ближайших десятков, сотен, тысяч и т.д.
        # Код приказывает Python округлить знач. stats.score до десятков и сохр. в rounded_score
        rounded_score = int(round(self.stats.score, -1))

        # Директива форматирования строки приказывает Python вставить запятые при преобразованияя числового значения.
        score_str = "{:,}".format(rounded_score)
        # эта строка передается на отрисовку методу render(), также передаем цвет фона и цвет текста
        self.score_image = self.font.render(score_str, True, self.text_color,
                                            self.ai_settings.bg_color)
        
        # Выводит счета в правой верхней части экрана. Расширяется в лево с ростом значения.
        # Чтобы счет всегда оставался выровненным по правой стороне, создаем прям. rect.
        self.score_rect = self.score_image.get_rect()
        self.score_rect.right = self.screen_rect.right - 20
        self.score_rect.top = 20
        
    def show_score(self):
        """Выводит счет игрока, рекордный счет и уровень на экран."""
        # Выводит счет игрока.
        self.screen.blit(self.score_image, self.score_rect)
        # Выводит рекордный счет на экран.
        self.screen.blit(self.high_score_image, self.high_score_rect)
        # Вывод Уровеня.
        self.screen.blit(self.level_image, self.level_rect)
        # Вывод кораблей, оставшихся у игрока на экран. Метод draw() для группы
        self.ships.draw(self.screen)

    def prep_high_score(self):
        """Преобразует рекордный счет в графическое изображение."""
        # Округляется до десятков.
        high_score = int(round(self.stats.high_score, -1))
        # Форматирется с запятыми.
        high_score_str = "{:,}".format(high_score)
        # Построение графического изображения.
        self.high_score_image = self.font.render(high_score_str, True,
                                                 self.text_color, self.ai_settings.bg_color)
        # Рекорд варавнивается по центру верхней стороны.
        self.high_score_rect = self.high_score_image.get_rect()
        # Горизонтальное выравнивание  прямоугольника по центру экрана.
        self.high_score_rect.centerx = self.screen_rect.centerx
        # Атрибут top прямоугольника приводиться в соответствие с верхней стороной изобр.счета.
        self.high_score_rect.top = self.score_rect.top

    def prep_level(self):
        """Преобразует уровень в графическое изображение."""
        self.level_image = self.font.render(str(self.stats.level), True,
                                            self.text_color, self.ai_settings.bg_color)
        # Уровень выводится под текущим счетом.
        self.level_rect = self.level_image.get_rect()
        # Атрибут right изображ. в соответствии в атрибутом right счета.
        self.level_rect.right = self.score_rect.right
        # Атрибут top сдвигается на 10 пикселей ниже нижнего края изобр.
        self.level_rect.top = self.score_rect.bottom + 10

    def prep_ships(self):
        """Сообщает количество оставшихся кораблей у игрока."""
        # Пустая группа для хранения кораблей
        self.ships = Group()
        # Цикл повторяется по одному разу для каждого корабля из stats.ships_left
        for ship_number in range(self.stats.ships_left):
            ship = Ship(self.ai_settings, self.screen)
            ship.rect.x = 10 + ship_number*ship.rect.width
            ship.rect.y = 10
            self.ships.add(ship)

    def prep_images(self):
        """Выводит изображения: Счет игрока, Рекорд, Уровень, Кол-во оставшихся кораблей."""
        # Счет игрока. Подготовка исходного изображения. Преобразует выводимый текст в изобр.
        self.prep_score()
        # Рекорд.
        self.prep_high_score()
        # Уровень.
        self.prep_level()
        # Количество оставшихся кораблей у игрока. (вызывается после prep_level)
        self.prep_ships()
