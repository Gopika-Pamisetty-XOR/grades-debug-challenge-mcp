import argparse
import csv
from pathlib import Path

from .gradebook import GradeBook


def main(argv=None):
    parser = argparse.ArgumentParser()
    parser.add_argument("--file", default="grades.csv")
    sub = parser.add_subparsers(dest="command")

    top = sub.add_parser("top")
    top.add_argument("count", nargs="?", type=int, default=10)

    sub.add_parser("report")

    add = sub.add_parser("add")
    add.add_argument("student")
    add.add_argument("subject")
    add.add_argument("score")

    student = sub.add_parser("student")
    student.add_argument("name")

    args = parser.parse_args(argv)
    path = Path(args.file)
    if not path.exists():
        module_dir = Path(__file__).resolve().parent
        candidates = [
            module_dir.parents[1] / "data" / path.name,
            module_dir.parents[2] / "T13-complex-problems" / "data" / path.name,
        ]
        for candidate in candidates:
            if candidate.exists():
                path = candidate
                break

    if args.command == "top":
        book = GradeBook.from_csv(path)
        for rank, item in enumerate(book.ranking()[:args.count], 1):
            print(f"{rank}. {item.name}: {item.average():g}")
        return 0

    if args.command == "add":
        try:
            score = float(args.score)
            if not 0 <= score <= 100:
                raise ValueError
        except ValueError:
            print("Invalid score")
            return 1

        with path.open("r", encoding="utf-8", newline="") as handle:
            rows = list(csv.DictReader(handle))
        rows.append({"student": args.student, "subject": args.subject, "score": str(args.score)})
        with path.open("w", encoding="utf-8", newline="") as handle:
            writer = csv.DictWriter(handle, fieldnames=["student", "subject", "score"])
            writer.writeheader()
            writer.writerows(rows)
        return 0

    if args.command == "student":
        book = GradeBook.from_csv(path)
        item = book.students.get(args.name)
        if item is None:
            print(f"No student named {args.name}")
            return 1
        print(f"{item.name}: average {item.average():g}")
        for subject, score in item.scores.items():
            print(f"{subject}: {score:g}")
        return 0

    if args.command == "report":
        book = GradeBook.from_csv(path)
        failing = ", ".join(book.failing())
        print(f"Below 60 average: {failing}")
        return 0

    return 0
