"""One score, two readers: the people in the room and a spreadsheet."""


class Score:
    """Knows the points. Change it when the quiz rules change."""

    def __init__(self, team: str, rounds: list[int]) -> None:
        self.team = team
        self.rounds = tuple(rounds)

    def total(self) -> int:
        return sum(self.rounds)


class QuizHost:
    """For the room. Change it when the jokes get old."""

    def announce(self, s: Score) -> str:
        return f"The {s.team} have {s.total()} points. Well played!"


class ScoreSheet:
    """For the spreadsheet. Change it when the columns change."""

    def row(self, s: Score) -> str:
        return ";".join([s.team, *map(str, s.rounds)])
