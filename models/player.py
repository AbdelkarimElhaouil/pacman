
class Player:
    def __init__(
            self, position: tuple[int, int], lives: int,
            score: int
        ):
        self.position = position
        self.lives = lives
        self.level = 1
        self.score = score
        self.is_hunting = False