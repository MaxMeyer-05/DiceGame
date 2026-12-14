from src.dice_game.storage.leaderboard import Leaderboard

class Player:
    PLAYER_START_MONEY = 100

    def __init__(self, name: str, leaderboard: Leaderboard):
        self.name = name.strip()
        self.leaderboard = leaderboard
        self.money = self.PLAYER_START_MONEY
        self.score = self.load_score()

    def is_broke(self) -> bool:
        """
        Check if the player is broke.

        Returns:
            bool: True if the player has no money left, False otherwise.
        """
        return self.money <= 0

    def can_afford(self, amount: int) -> bool:
        """
        Check if the player has enough money.

        Args:
            amount (int): The amount of money to check.

        Returns:
            bool: True if the player can afford the amount, False otherwise.
        """
        return 0 < amount <= self.money

    def adjust_money(self, amount: int):
        """
        Adjust the player's money by a certain amount.

        Args:
            amount (int): The amount to adjust the player's money by.
        """
        self.money += amount

    def load_score(self) -> int:
        """
        Load the player's score from the leaderboard.

        Returns:
            int: The player's score.
        """
        return self.leaderboard.get_score(self.name)

    def save_score(self) -> bool:
        """
        Save the player's score to the leaderboard.

        Returns:
            bool: True if the score is a new highscore, False otherwise.
        """
        target_score = self.money
        is_new_highscore = self.leaderboard.update_score(self.name, target_score)
        self.score = self.leaderboard.get_score(self.name)
        return is_new_highscore
