MIN_GRADE = 0
MAX_GRADE = 100
PASS_GRADE = 60


def parse_grades(line):
    return [int(item) for item in line.split()]


def validate_grades(grades):
    if not grades:
        return False
    for grade in grades:
        if grade < MIN_GRADE or grade > MAX_GRADE:
            return False
    return True


def average(grades):
    total = 0
    for grade in grades:
        total += grade
    return total / len(grades)


def highest(grades):
    result = grades[0]
    for grade in grades:
        if grade > result:
            result = grade
    return result


def lowest(grades):
    result = grades[0]
    for grade in grades:
        if grade < result:
            result = grade
    return result


def count_passed(grades, threshold=PASS_GRADE):
    passed = 0
    for grade in grades:
        if grade >= threshold:
            passed += 1
    return passed


def letter_grade(score):
    if score >= 90:
        return "A"
    if score >= 80:
        return "B"
    if score >= 70:
        return "C"
    if score >= PASS_GRADE:
        return "D"
    return "F"


def build_report(grades):
    mean = average(grades)
    passed = count_passed(grades)
    return [
        f"Кількість студентів: {len(grades)}",
        f"Середня оцінка: {mean:.2f} ({letter_grade(mean)})",
        f"Найвища оцінка: {highest(grades)}",
        f"Найнижча оцінка: {lowest(grades)}",
        f"Склали (>= {PASS_GRADE}): {passed}",
        f"Не склали: {len(grades) - passed}",
    ]


def run_tests():
    assert parse_grades("90 75 60") == [90, 75, 60]
    assert validate_grades([0, 50, 100])
    assert not validate_grades([])
    assert not validate_grades([50, 101])
    assert not validate_grades([-1])
    assert average([80, 90, 100]) == 90
    assert highest([5, 9, 3]) == 9
    assert lowest([5, 9, 3]) == 3
    assert count_passed([59, 60, 100]) == 2
    assert count_passed([59, 60, 100], threshold=100) == 1
    assert letter_grade(95) == "A"
    assert letter_grade(85) == "B"
    assert letter_grade(75) == "C"
    assert letter_grade(60) == "D"
    assert letter_grade(59.9) == "F"


run_tests()
grades = parse_grades(input("Введіть оцінки студентів (0-100) через пробіл: "))
if not validate_grades(grades):
    print("Помилка: потрібен непорожній список оцінок від 0 до 100")
else:
    for line in build_report(grades):
        print(line)