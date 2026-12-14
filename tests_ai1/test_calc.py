import pytest

from calc import letter_grade, gpa, scholarship, total_score


_LAB_LIMIT_XFAIL = pytest.mark.xfail(
    strict=True,
    raises=pytest.fail.Exception,
    reason="total_score нь 40-өөс их лабораторийн оноонд ValueError өгөхгүй байна",
)


# ==================================================
# 1. letter_grade
# ==================================================

@pytest.mark.parametrize(
    "score, expected",
    [
        (0, "F"),
        (45, "F"),
        (59.99, "F"),
        (60, "D"),
        (65, "D"),
        (69.99, "D"),
        (70, "C"),
        (75, "C"),
        (79.99, "C"),
        (80, "B"),
        (85, "B"),
        (89.99, "B"),
        (90, "A"),
        (95, "A"),
        (100, "A"),
    ],
)
def test_letter_grade_valid(score, expected):
    assert letter_grade(score) == expected


@pytest.mark.parametrize(
    "score",
    [-1, -0.01, 100.01, 101],
)
def test_letter_grade_invalid(score):
    with pytest.raises(ValueError):
        letter_grade(score)


# ==================================================
# 2. gpa
# ==================================================

@pytest.mark.parametrize(
    "scores, expected",
    [
        ([100], 4.0),
        ([80], 3.0),
        ([70], 2.0),
        ([60], 1.0),
        ([0], 0.0),
        ([90, 90, 100], 4.0),
        ([0, 40, 59.99], 0.0),
        ([95, 85, 75, 65, 55], 2.0),
        ([90, 80, 70], 3.0),
        ([100, 80], 3.5),
        ([90, 70, 60], 7 / 3),
        ([59.99, 60, 69.99, 70, 79.99,
          80, 89.99, 90], 2.0),
    ],
)
def test_gpa_valid(scores, expected):
    assert gpa(scores) == pytest.approx(expected)


def test_gpa_empty():
    with pytest.raises(ValueError):
        gpa([])


@pytest.mark.parametrize(
    "scores",
    [
        [-0.01],
        [100.01],
        [90, -1, 80],
        [70, 101, 90],
    ],
)
def test_gpa_invalid_scores(scores):
    with pytest.raises(ValueError):
        gpa(scores)


# ==================================================
# 3. scholarship
# ==================================================

@pytest.mark.parametrize(
    "gpa_val, credits, expected",
    [
        (0.0, 0, 0),
        (2.5, 15, 0),
        (2.99, 15, 0),

        # 50 хувийн тэтгэлэг
        (3.0, 0, 50),
        (3.0, 15, 50),
        (3.2, 12, 50),
        (3.39, 12, 50),
        (3.4, 11, 50),

        # 70 хувийн тэтгэлэг
        (3.4, 12, 70),
        (3.5, 13, 70),
        (3.79, 15, 70),

        # Кредитийн зааг
        (3.8, 11, 50),
        (3.8, 14, 70),

        # 100 хувийн тэтгэлэг
        (3.8, 15, 100),
        (3.9, 18, 100),

        # GPA-ийн дээд хязгаар
        (4.0, 0, 50),
        (4.0, 12, 70),
        (4.0, 15, 100),
    ],
)
def test_scholarship_without_violation(gpa_val, credits, expected):
    assert scholarship(gpa_val, credits, False) == expected


@pytest.mark.parametrize(
    "gpa_val, credits",
    [
        (0.0, 0),
        (2.99, 15),
        (3.0, 12),
        (3.4, 12),
        (3.8, 15),
        (4.0, 18),
    ],
)
def test_scholarship_with_violation(gpa_val, credits):
    # Зөрчилтэй бол тэтгэлэг олгохгүй.
    assert scholarship(gpa_val, credits, True) == 0


@pytest.mark.parametrize("has_violation", [False, True])
@pytest.mark.parametrize(
    "gpa_val, credits",
    [
        (-0.01, 15),
        (4.01, 15),
        (3.8, -1),
    ],
)
def test_scholarship_invalid(gpa_val, credits, has_violation):
    with pytest.raises(ValueError):
        scholarship(gpa_val, credits, has_violation)


# ==================================================
# 4. total_score
# ==================================================

@pytest.mark.parametrize(
    "att, lab, quiz1, quiz2, exam, expected",
    [
        # Бүх бүрэлдэхүүний доод хязгаар
        (0, 0, 0, 0, 0, 0),

        # Бүх бүрэлдэхүүний дээд хязгаар
        (10, 40, 10, 10, 30, 100),

        # Ердийн утгууд
        (8, 35, 7, 9, 25, 84),
        (5, 20, 5, 5, 15, 50),

        # Бүрэлдэхүүн бүрийн дээд хязгаар
        (10, 0, 0, 0, 0, 10),
        (0, 40, 0, 0, 0, 40),
        (0, 0, 10, 0, 0, 10),
        (0, 0, 0, 10, 0, 10),
        (0, 0, 0, 0, 30, 30),

        # Бутархай оноо
        (9.5, 39.5, 8.5, 7.5, 29.5, 94.5),

        # ШИНЭ: Дээд хязгаараас 0.01-ээр бага

        # Ирц: 10 - 0.01 = 9.99
        pytest.param(
            9.99, 20, 5, 5, 15, 54.99,
            id="att-max-minus-0.01",
        ),

        # Лаборатори: 40 - 0.01 = 39.99
        pytest.param(
            5, 39.99, 5, 5, 15, 69.99,
            id="lab-max-minus-0.01",
        ),

        # Сорил 1: 10 - 0.01 = 9.99
        pytest.param(
            5, 20, 9.99, 5, 15, 54.99,
            id="quiz1-max-minus-0.01",
        ),

        # Сорил 2: 10 - 0.01 = 9.99
        pytest.param(
            5, 20, 5, 9.99, 15, 54.99,
            id="quiz2-max-minus-0.01",
        ),

        # Шалгалт: 30 - 0.01 = 29.99
        pytest.param(
            5, 20, 5, 5, 29.99, 64.99,
            id="exam-max-minus-0.01",
        ),
    ],
)
def test_total_score_valid(att, lab, quiz1, quiz2, exam, expected):
    result = total_score(att, lab, quiz1, quiz2, exam)

    assert result == pytest.approx(expected)
    assert 0 <= result <= 100


@pytest.mark.parametrize(
    "att, lab, quiz1, quiz2, exam",
    [
        # Ирц: 0-10
        pytest.param(-1, 20, 5, 5, 15, id="att-below-min"),
        pytest.param(11, 20, 5, 5, 15, id="att-above-max"),

        # Лаборатори: 0-40
        pytest.param(5, -1, 5, 5, 15, id="lab-below-min"),
        pytest.param(
            5, 41, 5, 5, 15,
            id="lab-above-max",
            marks=_LAB_LIMIT_XFAIL,
        ),

        # Сорил 1: 0-10
        pytest.param(5, 20, -1, 5, 15, id="quiz1-below-min"),
        pytest.param(5, 20, 11, 5, 15, id="quiz1-above-max"),

        # Сорил 2: 0-10
        pytest.param(5, 20, 5, -1, 15, id="quiz2-below-min"),
        pytest.param(5, 20, 5, 11, 15, id="quiz2-above-max"),

        # Шалгалт: 0-30
        pytest.param(5, 20, 5, 5, -1, id="exam-below-min"),
        pytest.param(5, 20, 5, 5, 31, id="exam-above-max"),

        # Нийт оноо 100-аас хэтрэх хүчингүй оролт
        pytest.param(
            10, 50, 10, 10, 30,
            id="lab-50-total-over-100",
            marks=_LAB_LIMIT_XFAIL,
        ),

        # ШИНЭ: Дээд хязгаараас 0.01-ээр их

        # Ирц: 10 + 0.01 = 10.01
        pytest.param(
            10.01, 20, 5, 5, 15,
            id="att-max-plus-0.01",
        ),

        # Лаборатори: 40 + 0.01 = 40.01
        pytest.param(
            5, 40.01, 5, 5, 15,
            id="lab-max-plus-0.01",
            marks=_LAB_LIMIT_XFAIL,
        ),

        # Сорил 1: 10 + 0.01 = 10.01
        pytest.param(
            5, 20, 10.01, 5, 15,
            id="quiz1-max-plus-0.01",
        ),

        # Сорил 2: 10 + 0.01 = 10.01
        pytest.param(
            5, 20, 5, 10.01, 15,
            id="quiz2-max-plus-0.01",
        ),

        # Шалгалт: 30 + 0.01 = 30.01
        pytest.param(
            5, 20, 5, 5, 30.01,
            id="exam-max-plus-0.01",
        ),
    ],
)
def test_total_score_invalid(att, lab, quiz1, quiz2, exam):
    with pytest.raises(ValueError):
        total_score(att, lab, quiz1, quiz2, exam)
