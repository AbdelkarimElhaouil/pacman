
class Player:
    def __init__(
            self, x: int, y: int, lives: int,
            score: int
        ):
        self.x = x
        self.y = y
        self.lives = lives
        self.level = 1
        self.score = score
        self.is_hunting = False