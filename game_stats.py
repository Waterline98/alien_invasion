import json

class GameStats():
    """Отслеживание статистики для игры Alien Invasion."""
    def __init__(self, ai_settings):
        """Инициализирует статистику."""
        self.ai_settings = ai_settings
        self.reset_stats()

        # Рекорд не должен сбрасываться.
        self.high_score = self.high_score_user()
        #self.high_score = sb.prep_high_score()

        # Игра Alien Invasion запускается в активном состоянии.
        #self.game_active = True
        # Игра запускается в неактивном состоянии. т.к. мы добавим кнопку Play
        self.game_active = False


    def reset_stats(self):
        """
        Инициализирует статистику, изменяющуюся в ходе игры. 
        (Которая сбрасывается в начале новой игры.)
        """
        self.ships_left = self.ai_settings.ship_limit
        # На все время работы Alien Invasion будет созд. один экз. GameStats, 
        # но часть статистики должна сбрасываться в начале каждой новой игры. 
        # Для этого большая часть стат. будет иниц. в методе reset_stats() вместо __init__(). 
        # Этот метод будет вызываться из __init__(), 
        # чтобы стат. правильно иниц. при первом созд. экз. GameStats, 
        # а метод reset_stats() будет вызываться в начале каждой новой игры.
        
        # Счет, сбрасывается при запуске новой игры.
        self.score = 0
        # Уровень, сбрасывается при запуске новой игры.
        self.level = 1

    def high_score_user(self):
        """Загружает рекорд игрока в начале новой игры."""
        file_high_score = 'file_game_stats/high_score.json'
        with open(file_high_score) as f:
            record = json.load(f)
            return(record)

    def write_high_score_users(self):
        """Записывает рекорд игрока."""
        file_high_score = 'file_game_stats/high_score.json'
        with open(file_high_score, 'w') as f:
            json.dump(self.high_score, f)