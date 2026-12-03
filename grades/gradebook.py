import csv
from pathlib import Path
from statistics import median

from .models import Student


class GradeBook:
    def __init__(self, students=None, warnings=None):
        self.students = students or {}
        self.warnings = warnings or []

    @classmethod
    def from_csv(cls, path):
        path = Path(path)
        students = {}
        warnings = []
        with path.open("r", encoding="utf-8", newline="") as handle:
            reader = csv.DictReader(handle)
            for row in reader:
                name = row["student"].strip()
                subject = row["subject"].strip()
                raw_score = (row.get("score") or "").strip()
                student = students.setdefault(name, Student(name, {}))
                try:
                    score = float(raw_score)
                    if not 0 <= score <= 100:
                        raise ValueError
                    student.scores[subject] = score
                except ValueError:
                    warnings.append(f"{name}: invalid score for {subject}")
        return cls(students, warnings)

    def ranking(self):
        return sorted(self.students.values(), key=lambda student: student.average(), reverse=True)

    def failing(self):
        return [name for name, student in self.students.items() if student.average() < 60]

    def subject_stats(self, subject):
        values = [student.scores[subject] for student in self.students.values() if subject in student.scores]
        if not values:
            return {"count": 0, "median": None}
        return {"count": len(values), "median": median(values)}
