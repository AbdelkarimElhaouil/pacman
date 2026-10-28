from gameInitializer import GameInitializer
from engine import GameEngine
from gameDisplayer import GameDisplayer

if __name__ == "__main__":
    gameConfig = {
        "size": (15, 15)
    } # parser.parse(file)
    game = GameInitializer(gameConfig)
    engine = GameEngine(game)
    displayer = GameDisplayer(engine)

