class Ghost:
    def __init__(self, id: int, position: tuple[int, int]):
        self.id = id
        self.position = position
        self.is_alive = True
        self.is_edible = False
