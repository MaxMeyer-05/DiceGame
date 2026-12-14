from src.dice_game.console.game_render import GameRender

class InputHandler:
    MIN_DICE = 1
    MAX_DICE = 6

    def __init__(self, renderer: GameRender) -> None:
        self.renderer = renderer

    def input_menu_choice(self) -> str:
        """
        Prompt the user to choose an option from the menu.

        Returns:
            str: The user's menu choice.
        """
        return input("Choose > ").strip()

    def input_username(self) -> str:
        """
        User has to enter a username.

        Returns:
            str: The entered username.
        """
        while True:
            username = input("Enter your Username: ").strip()
            if username:
                return username
            self.renderer.show_message("Username cannot be empty - Try again")

    def input_bet_money(self, max_money: int) -> int:
        """
        User has to enter the amount of money they want to bet.

        Args:
            max_money (int): The maximum amount of money the player can bet.

        Returns:
            int: The amount of money the player wants to bet.
        """
        while True:
            try:
                money_bet = int(input("How much money do you want to bet?: "))
            except ValueError:
                self.renderer.show_message("Invalid input - Try again")
                continue

            if money_bet <= 0:
                self.renderer.show_message("Bet must be greater than 0 - Try again")
            elif money_bet > max_money:
                self.renderer.show_message(f"You cannot bet more than {max_money}$ - Try again")
            else:
                return money_bet

    def input_bet_dice(self) -> int:
        """
        User has to enter the number they want to bet on the dice.

        Returns:
            int: The number the player wants to bet on.
        """
        while True:
            try:
                bet_number = int(input(f"Bet on a number from {self.MIN_DICE}-{self.MAX_DICE}: "))
            except ValueError:
                self.renderer.show_message("Invalid input - Try again")
                continue

            if self.MIN_DICE <= bet_number <= self.MAX_DICE:
                return bet_number
            self.renderer.show_message(f"A dice only goes from {self.MIN_DICE}-{self.MAX_DICE} - Try again")

    def play_another_round(self) -> bool:
        """
        Ask the user if they want to play another round.

        Returns:
            bool: True if the user wants to play another round, False otherwise.
        """
        self.renderer.show_message("Play another round?")
        while True:
            selection = input("[Y/n] > ").strip().lower()
            if selection in ("", "y", "yes"):
                return True
            if selection in ("n", "no"):
                return False
            self.renderer.show_message("Please enter 'y' or 'n'.")

    def wait_for_enter(self, prompt: str = "\nPress Enter to return..."):
        """
        Wait for the user to press Enter.

        Args:
            prompt (str): The prompt to display to the user.
        """
        input(prompt)