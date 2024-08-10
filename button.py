import pygame.font # модуль pygame.font позволяет Pygame выводить текст на экран.

class Button():
    """
    Класс для создания кнопок.(заполненного 
    прямоугольника с текстовой надписью)
    """
    def __init__(self, ai_settings, screen, msg):
        """Инициализирует атрибуты кнопки."""
        self.screen = screen
        self.screen_rect = screen.get_rect()

        # Назначение размеров и свойств кнопок.
        self.width, self.height = 200, 50
        self.button_color = (36, 18, 54)
        self.text_color = (255, 255, 255)
        # Подготовка атрибута font для вывода текста. 
        # Аргумент None сообщ, что для выводв текста 
        # должет исп. шрифт по умолч., а 48 это размер текста. 
        self.font = pygame.font.SysFont(None,48)

        #  Построение объкта rect кнопки и выравнивание по центру экрана.
        self.rect = pygame.Rect(0, 0, self.width,self.height)
        self.rect.center = self.screen_rect.center

        # Сообщение кнопки создается только один раз. 
        # Вывод стоки текста в виде графического изобр
        self.prep_msg(msg)

    def prep_msg(self, msg):
        """Преобразует msg в прямоугольник и выравнивает текст по центру."""
        # Метод prep_msg() должен получить параметр self и текст. 
        # Вызов font.render() преобразует тексте, хран. в msg. в изображение, 
        # которое затем сохранятся в msg_image. Так же передается логический признак 
        # режима сглаж. текста(True), Цвет шрифта и Цвет фона.
        self.msg_image = self.font.render(msg, True, self.text_color,
                                           self.button_color)
        # Изобр. текста выравнивается по центру кнопки
        self.msg_image_rect = self.msg_image.get_rect()
        self.msg_image_rect.center = self.rect.center
        
    def draw_button(self):
        """Вызывается для отображения кнопки на экране."""
        # Отображение пустой кнопки и вывод сообщения.
        # Метод screen.fill() рисует прям. часть кнопки.
        self.screen.fill(self.button_color, self.rect)
        # Вызов метода screen.blit() выводит изобр.текста на экран
        #  с передачей изображ и объекта rect, связанного с изобр.
        self.screen.blit(self.msg_image, self.msg_image_rect)


