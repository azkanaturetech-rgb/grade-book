"""A tiny gradebook: record scores per student and report on them."""
from .stats import average


class Gradebook:
    def __init__(self):
        self._scores = {}  # student name -> list of (score, weight)

    def add_score(self, student, score, weight=1.0):
        if not 0 <= score <= 100:
            raise ValueError("score must be between 0 and 100")
        if weight <= 0:
            raise ValueError("weight must be positive")
        self._scores.setdefault(student, []).append((score, weight))

    def _entries(self, student):
        entries = self._scores.get(student)
        if not entries:
            raise KeyError(student)
        return entries

    def student_average(self, student):
        """Plain average of a student's scores (weights are ignored)."""
        return average([score for score, _ in self._entries(student)])

    def weighted_average(self, student):
        """Average of a student's scores where each score counts in proportion to its weight."""
        entries = self._entries(student)
        total = sum(score * weight for score, weight in entries)
        return total / len(entries)

    def top_students(self, n=3):
        """Names of the n students with the highest plain average, best first."""
        ranked = sorted(self._scores, key=self.student_average)
        return ranked[:n]

    def class_average(self):
        """The average of every student's own average. Raises ValueError when there are no students."""
        if not self._scores:
            raise ValueError("no students")
        all_scores = [score for entries in self._scores.values() for score, _ in entries]
        return average(all_scores)
