import random
import time

from src.dice_game.console.game_render import GameRender
from src.dice_game.console.input import InputHandler
from src.dice_game.storage.leaderboard import Leaderboard
from src.dice_game.gameplay.player import Player

class GameLogic:
    DICE_COUNT = 3
    DICE_SIDES = 6

    def __init__(self) -> None:
        self.renderer = GameRender()
        self.input_handler = InputHandler(self.renderer)
        self.leaderboard = Leaderboard()

        self.cheat_status = False
        self.player: Player | None = None

    def roll_dice(self, bet_number: int) -> list[int]:
        """
        Roll the dice.

        Args:
            bet_number (int): The number the player is betting on.

        Returns:
            list[int]: The results of the dice roll.
        """
        if self.cheat_status:
            return [bet_number, random.randint(1, 2), bet_number]
        return [random.randint(1, self.DICE_SIDES) for _ in range(self.DICE_COUNT)]

    def calculate_payout(self, dice_results: list[int], bet_number: int, money_bet: int) -> tuple[int, int]:
        """
        Calculate the payout for a round.

        Args:
            dice_results (list[int]): The results of the dice roll.
            bet_number (int): The number the player is betting on.
            money_bet (int): The amount of money the player bet.

        Returns:
            tuple[int, int]: A tuple containing the number of matching dice and the net change in money.
        """
        matching_dice = dice_results.count(bet_number)
        if matching_dice == 0:
            return 0, -money_bet
        return matching_dice, money_bet * matching_dice

    def play_round(self, player: Player):
        """
        Play a single round of the game for the given player.

        Args:
            player (Player): The player participating in the round.
        """
        self.renderer.show_balance(player.money)

        # Get the player's bet for this round.
        money_bet = self.input_handler.input_bet_money(player.money)
        bet_number = self.input_handler.input_bet_dice()
        self.renderer.show_bet_summary(money_bet, bet_number)

        # Roll the dice and calculate the outcome.
        dice_results = self.roll_dice(bet_number)
        self.renderer.show_dice_roll(dice_results)

        matching_dice, net_change = self.calculate_payout(dice_results, bet_number, money_bet)

        player.adjust_money(net_change)
        self.renderer.show_round_result(matching_dice, net_change)

    def game_loop(self):
        """
        The game loop.
        """
        # Clear the console and get the player's username.
        self.renderer.clear_console()
        username = self.input_handler.input_username()
        self.player = Player(username, self.leaderboard)

        # Start the game loop and continue until the player is broke or chooses to quit.
        while not self.player.is_broke():
            self.renderer.clear_console()
            self.play_round(self.player)

            if self.player.is_broke():
                self.renderer.show_game_over()
                time.sleep(2)
                break

            if not self.input_handler.play_another_round():
                is_new_highscore = self.player.save_score()
                self.renderer.show_cashout(self.player.money, is_new_highscore)
                self.input_handler.wait_for_enter()
                break

    def run(self):
        """
        Run the main loop of the game.
        """
        while True:
            self.renderer.show_menu()
            choice = self.input_handler.input_menu_choice()

            match choice:
                case "1":
                    self.game_loop()
                case "2":
                    self.leaderboard.load_leaderboard()
                    self.renderer.show_leaderboard(self.leaderboard.scores)
                    self.input_handler.wait_for_enter()
                case "3":
                    self.renderer.show_credits()
                    self.input_handler.wait_for_enter()
                case "4":
                    break
                case "5":
                    if not self.cheat_status:
                        self.cheat_status = True
                        self.renderer.show_message("Cheats activated!")
                        time.sleep(1.5)
                    else:
                        self.cheat_status = False
                        self.renderer.show_message("Cheats deactivated!")
                        time.sleep(1.5)
                case _:
                    self.renderer.show_message("Invalid choice - Try again")
                    time.sleep(1.5)