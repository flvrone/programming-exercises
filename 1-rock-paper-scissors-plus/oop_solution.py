from enum import Enum
from typing import Protocol, override, Self
import random


class GameSign(Enum):
    ROCK = 1
    PAPER = 2
    SCISSORS = 3

    @classmethod
    def from_user_input(cls, sign: str) -> Self | None:
        try:
            if sign.isdigit():
                return cls(int(sign))
            else:
                return cls[sign.strip().upper()]
        except (ValueError, KeyError):
            return None


class GameOutcome(Enum):
    VICTORY = 1
    DRAW = 2
    DEFEAT = 3


class Opponent(Protocol):
    def make_choice(self, player_choice: GameSign) -> GameSign: ...


class FairOpponent(Opponent):
    @override
    def make_choice(self, player_choice: GameSign) -> GameSign:
        return random.choice(list(GameSign))


class LosingOpponent(Opponent):
    @override
    def make_choice(self, player_choice: GameSign) -> GameSign:
        match player_choice:
            case GameSign.ROCK:
                return GameSign.SCISSORS
            case GameSign.PAPER:
                return GameSign.ROCK
            case GameSign.SCISSORS:
                return GameSign.PAPER


class Game:
    def __init__(self, opponent: Opponent) -> None:
        self.opponent: Opponent = opponent

    def get_player_choice(self) -> GameSign:
        result = None
        while not result:
            choice = input("Make your choice! (Rock/Paper/Scissors) -> ")
            result = GameSign.from_user_input(choice)
            if not result:
                print("Invalid choice! Try again.")
        return result

    def get_opponent_choice(self, player_choice: GameSign) -> GameSign:
        return self.opponent.make_choice(player_choice)

    def resolve(self, plyr: GameSign, opp: GameSign) -> GameOutcome:
        if plyr == opp:
            return GameOutcome.DRAW
        elif (
            (plyr == GameSign.ROCK and opp == GameSign.SCISSORS)
            or (plyr == GameSign.SCISSORS and opp == GameSign.PAPER)
            or (plyr == GameSign.PAPER and opp == GameSign.ROCK)
        ):
            return GameOutcome.VICTORY
        else:
            return GameOutcome.DEFEAT

    def play(self) -> None:
        plyr_choice = self.get_player_choice()
        print("---")
        print(f"You chose {plyr_choice.name.capitalize()}...")

        opp_choice = self.get_opponent_choice(plyr_choice)
        print(f"Your opponent chose {opp_choice.name.capitalize()}...")
        print("---")

        outcome = self.resolve(plyr_choice, opp_choice)
        match outcome:
            case GameOutcome.VICTORY:
                print("You win! Congratulations!")
            case GameOutcome.DRAW:
                print("It's a draw! Should you try again?")
            case GameOutcome.DEFEAT:
                print("You lose! Bad luck, huh?")


if __name__ == "__main__":
    opponent: Opponent = FairOpponent()
    answer = input("Play easy mode? (y/N) -> ")
    if answer.strip().lower() == "y":
        print("! Easy mode !")
        opponent = LosingOpponent()
    print("---")

    game = Game(opponent)
    game.play()
