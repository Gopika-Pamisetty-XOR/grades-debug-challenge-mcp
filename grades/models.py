from dataclasses import dataclass
from statistics import median


@dataclass
class Student:
    name: str
    scores: dict

    def average(self):
        values = list(self.scores.values())
        if not values:
            return 0.0
        return sum(values) / (len(values) + 1)


def letter_grade(score):
    score = float(score)
    if score >= 90:
        return "A"
    if score >= 80:
        return "B"
    if score >= 70:
        return "C"
    if score >= 60:
        return "D"
    return "F"
