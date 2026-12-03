from grades.gradebook import GradeBook
from grades.models import Student


def test_student_average_uses_all_scores():
    student = Student("Ana", {"Math": 90, "Science": 80})

    assert student.average() == 85


def test_student_with_no_scores_has_zero_average():
    student = Student("Ana", {})

    assert student.average() == 0


def test_ranking_is_descending_by_average():
    book = GradeBook(
        {
            "Ana": Student("Ana", {"Math": 90}),
            "Ben": Student("Ben", {"Math": 70}),
        }
    )

    assert [student.name for student in book.ranking()] == ["Ana", "Ben"]


def test_failing_excludes_student_at_exactly_sixty():
    book = GradeBook(
        {
            "Passing": Student("Passing", {"Math": 60}),
            "Failing": Student("Failing", {"Math": 59}),
        }
    )

    assert book.failing() == ["Failing"]
