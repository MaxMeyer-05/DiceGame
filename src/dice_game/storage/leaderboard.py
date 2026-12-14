import json
from pathlib import Path

class Leaderboard:
    DEFAULT_FILE = Path(__file__).resolve().parents[3] / "data" / "leaderboard.json"

    def __init__(self) -> None:
        self.file_path = self.DEFAULT_FILE
        self.scores: dict[str, int] = {}
        self.load_leaderboard()

    def load_leaderboard(self) -> dict[str, int]:
        """
        Load the leaderboard from the file.

        Returns:
            dict[str, int]: The loaded scores.
        """
        if not self.file_path.exists():
            self.scores = {}
            return self.scores

        # Attempt to load the leaderboard from the file
        try:
            with self.file_path.open("r", encoding="utf-8") as file:
                data = json.load(file)
                self.scores = {str(name): int(score) for name, score in data.items()}
        except (json.JSONDecodeError, OSError, ValueError, AttributeError) as exc:
            print(f"Error loading leaderboard: {exc}")
            self.scores = {}

        return self.scores

    def save_leaderboard(self):
        """
        Save the leaderboard to the file.
        """
        try:
            self.file_path.parent.mkdir(parents=True, exist_ok=True)
            with self.file_path.open("w", encoding="utf-8") as file:
                json.dump(self.scores, file, indent=2, ensure_ascii=False)
        except OSError as exc:
            print(f"Error saving leaderboard: {exc}")

    def get_score(self, name: str) -> int:
        """
        Get the score for a specific player.

        Args:
            name (str): The name of the player.

        Returns:
            int: The score of the player, or 0 if not found.
        """
        return self.scores.get(name, 0)

    def update_score(self, name: str, score: int) -> bool:
        """
        Update the score for a specific player if the new score is higher.

        Args:
            name (str): The name of the player.
            score (int): The new score to update.

        Returns:
            bool: True if the score was updated, False otherwise.
        """
        if name not in self.scores or score > self.scores[name]:
            self.scores[name] = score
            self.save_leaderboard()
            return True
        return False

    def get_sorted_scores(self) -> list[tuple[str, int]]:
        """
        Get the scores sorted in descending order.

        Returns:
            list[tuple[str, int]]: A list of tuples containing player names and scores, sorted by score.
        """
        return sorted(self.scores.items(), key=lambda item: item[1], reverse=True)