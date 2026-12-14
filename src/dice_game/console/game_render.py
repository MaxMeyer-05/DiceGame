import os
import time
import subprocess

class GameRender:
    def clear_console(self):
        """
        Clear the console.
        """
        subprocess.run("cls" if os.name == "nt" else "clear", shell=True, check=False)

    def show_menu(self) -> None:
        """
        Show the main menu.
        """
        self.clear_console()
        print("-----------| Main Menu |-----------\n")
        print("        1 - Start playing")
        print("        2 - Show Leaderboard")
        print("        3 - Show Credits")
        print("        4 - Close Game")
        print("\n-----------------------------------\n")

    def show_credits(self):
        """
        Show the credits screen.
        """
        self.clear_console()
        print("-----------| CREDITS |-------------\n")
        print("Made by Max, Joel and Cedric")
        print("\n-----------------------------------")

    def show_leaderboard(self, scores: dict[str, int]) -> None:
        self.clear_console()
        print("-----------| LEADERBOARD |-----------\n")

        if not scores:
            print("No entries yet.")
        else:
            sorted_scores = sorted(scores.items(), key=lambda item: item[1], reverse=True)
            for rank, (name, score) in enumerate(sorted_scores, start=1):
                print(f"{rank}. {name}: {score}$")

        print("\n-------------------------------------")

    def show_balance(self, money: int):
        """
        Show the current balance of the player.

        Args:
            money (int): The current balance of the player.
        """
        print(f"Your current balance is: {money}$")

    def show_bet_summary(self, money_bet: int, bet_number: int):
        """
        Show a summary of the player's bet.

        Args:
            money_bet (int): The amount of money bet.
            bet_number (int): The number the player bet on.
        """
        print(f"\nYou bet {money_bet}$ on number {bet_number}.\n")

    def show_dice_roll(self, dice_results: list[int], delay: float = 0.8):
        """
        Show the results of the dice roll.

        Args:
            dice_results (list[int]): The results of the dice roll.
            delay (float): The delay between showing each dice result.
        """
        print("Rolling...")

        # Display each dice result with a delay in between
        for index, value in enumerate(dice_results):
            if delay > 0:
                time.sleep(delay)
            separator = " - " if index < len(dice_results) - 1 else "\n"
            print(f"{value}{separator}", end="", flush=True)
        if delay > 0:
            time.sleep(delay)

    def show_round_result(self, matching_dice: int, net_change: int):
        """
        Show the result of the round.

        Args:
            matching_dice (int): The number of dice that matched the bet.
            net_change (int): The net change in the player's money.
        """
        if matching_dice == 0:
            print(f"\nYou lost {abs(net_change)}$!")
        elif matching_dice == 3:
            print(f"\nJackpot!!! (+{net_change}$)")
        else:
            times_label = "time" if matching_dice == 1 else "times"
            print(f"\nYou won {matching_dice} {times_label}! (+{net_change}$)")

    def show_cashout(self, final_money: int, is_new_highscore: bool = False):
        """
        Show the cashout screen with the final money and highscore status.

        Args:
            final_money (int): The final amount of money the player has.
            is_new_highscore (bool): Whether the player achieved a new highscore.
        """
        print(f"\nYou managed to get: {final_money}$")
        if is_new_highscore:
            print("New personal highscore!")

    def show_game_over(self):
        """
        Show the game over screen.
        """
        print("\nYou lost all your money - Game over")

    def show_message(self, message: str):
        """
        Show a generic message to the player.

        Args:
            message (str): The message to display.
        """
        print(f"\n{message}")