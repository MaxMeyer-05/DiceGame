import sys
from pathlib import Path

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from src.dice_game.gameplay.game_logic import GameLogic

def main():
    game = GameLogic()
    game.run()

if __name__ == "__main__":
    main()
