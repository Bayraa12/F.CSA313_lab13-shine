"""
calc.py модулийн pytest тестүүд.

Хүлээгдэж буй үр дүнг calc.py-н docstring дахь СПЕЦИФИКАЦИаас авсан
(хэрэгжүүлэлтийн кодоос биш).
"""
import pytest

from calc import letter_grade, gpa, scholarship, total_score


_LAB_LIMIT_XFAIL = pytest.mark.xfail(
    strict=True,
    raises=pytest.fail.Exception,
    reason="total_score нь 40-өөс их лабораторийн оноонд ValueError өгөхгүй байна",
)


# ---------------------------------------------------------------------------
# letter_grade
# ---------------------------------------------------------------------------

@pytest.mark.parametrize(
    "score, expected",
    [
        # ердийн утга
        (95, "A"),
        (85, "B"),
        (75, "C"),
        (65, "D"),
        (30, "F"),
        # зааг утга
        (100, "A"),
        (90, "A"),
        (89.99, "B"),
        (80, "B"),
        (79.99, "C"),
        (70, "C"),
        (69.99, "D"),
        (60, "D"),
        (59.99, "F"),
        (0, "F"),
    ],
)
def test_letter_grade_valid(score, expected):
    assert letter_grade(score) == expected


@pytest.mark.parametrize("score", [-0.01, -1, -100, 100.01, 101, 1000])
def test_letter_grade_out_of_range_raises(score):
    with pytest.raises(ValueError):
        letter_grade(score)


# ---------------------------------------------------------------------------
# gpa
# ---------------------------------------------------------------------------

@pytest.mark.parametrize(
    "scores, expected",
    [
        ([90], 4.0),
        ([85], 3.0),
        ([75], 2.0),
        ([65], 1.0),
        ([30], 0.0),
        ([100, 100], 4.0),
        ([0, 0, 0], 0.0),
        ([90, 80], 3.5),                  # A + B
        ([95, 85, 75, 65, 30], 2.0),      # A B C D F -> (4+3+2+1+0)/5
        ([89.99, 90], 3.5),               # зааг: B + A
        ([59.99, 60], 0.5),               # зааг: F + D
        ((90, 70), 3.0),                  # tuple оролт: A + C
    ],
)
def test_gpa_valid(scores, expected):
    assert gpa(scores) == pytest.approx(expected)


@pytest.mark.parametrize("scores", [[], ()])
def test_gpa_empty_raises(scores):
    with pytest.raises(ValueError):
        gpa(scores)


@pytest.mark.parametrize(
    "scores",
    [[101], [-1], [90, 101], [-0.01, 80], [80, 70, 1000]],
)
def test_gpa_invalid_score_raises(scores):
    with pytest.raises(ValueError):
        gpa(scores)


# ---------------------------------------------------------------------------
# scholarship
# ---------------------------------------------------------------------------

@pytest.mark.parametrize(
    "gpa_val, credits, expected",
    [
        # ердийн утга
        (4.0, 20, 100),
        (3.5, 20, 70),
        (3.2, 18, 50),
        (2.0, 18, 0),
        # 100% босго: gpa >= 3.8 ба credits >= 15
        (3.8, 15, 100),
        (3.79, 15, 70),
        (3.8, 14, 70),
        # 70% босго: gpa >= 3.4 ба credits >= 12
        (3.8, 12, 70),
        (3.4, 12, 70),
        (3.39, 12, 50),
        (3.4, 11, 50),
        # 50% босго: gpa >= 3.0 (credits-ээс үл хамаарна)
        (3.0, 0, 50),
        (3.0, 15, 50),
        (3.0, 30, 50),
        (2.99, 20, 0),
        # хязгаарын утгууд
        (0, 0, 0),
        (4, 0, 50),
    ],
)
def test_scholarship_no_violation(gpa_val, credits, expected):
    assert scholarship(gpa_val, credits, False) == expected


@pytest.mark.parametrize(
    "gpa_val, credits",
    [(4.0, 20), (3.8, 15), (3.4, 12), (3.0, 0), (1.0, 5), (0, 0)],
)
def test_scholarship_violation_gives_zero(gpa_val, credits):
    assert scholarship(gpa_val, credits, True) == 0


@pytest.mark.parametrize(
    "gpa_val, credits",
    [(-0.01, 15), (-1, 15), (4.01, 15), (5, 15), (3.5, -1), (3.5, -0.5)],
)
@pytest.mark.parametrize("has_violation", [False, True])
def test_scholarship_invalid_input_raises(gpa_val, credits, has_violation):
    with pytest.raises(ValueError):
        scholarship(gpa_val, credits, has_violation)


# ---------------------------------------------------------------------------
# total_score
# ---------------------------------------------------------------------------

# Бүх бүрэлдэхүүн хүчинтэй суурь оролт
VALID = dict(att=5, lab=20, quiz1=5, quiz2=5, exam=15)

# (бүрэлдэхүүн, доод хязгаар, дээд хязгаар) — спецификацаас
LIMITS = [
    ("att", 0, 10),
    ("lab", 0, 40),
    ("quiz1", 0, 10),
    ("quiz2", 0, 10),
    ("exam", 0, 30),
]


def _case(name, value, *, marks=()):
    """Нэг (бүрэлдэхүүн, утга) оролтыг өөрийн id-тай тусдаа тест болгоно."""
    return pytest.param(name, value, id=f"{name}={value}", marks=marks)


# Заагийн оролтуудыг for давталтын оронд тусдаа pytest.param болгон задалсан:
# нэг оролт унахад бусад нь үргэлжлэн ажиллана.
ACCEPTED_BOUNDARY_CASES = [
    _case(name, value) for name, low, high in LIMITS for value in (low, high)
]
BELOW_LOWER_CASES = [
    _case(name, value)
    for name, low, high in LIMITS
    for value in (low - 0.01, low - 1)
]
ABOVE_UPPER_PLUS_001_CASES = [
    _case(name, high + 0.01, marks=_LAB_LIMIT_XFAIL if name == "lab" else ())
    for name, low, high in LIMITS
]
ABOVE_UPPER_PLUS_1_CASES = [
    _case(name, high + 1, marks=_LAB_LIMIT_XFAIL if name == "lab" else ())
    for name, low, high in LIMITS
]
LAB_ABOVE_40_CASES = [
    _case("lab", lab, marks=_LAB_LIMIT_XFAIL) for lab in (41, 45, 50)
]


@pytest.mark.parametrize(
    "att, lab, quiz1, quiz2, exam, expected",
    [
        (5, 20, 5, 5, 15, 50),      # ердийн
        (8, 30, 7, 9, 20, 74),      # ердийн
        (0, 0, 0, 0, 0, 0),         # бүгд доод хязгаарт
        (10, 40, 10, 10, 30, 100),  # бүгд дээд хязгаарт
        (10, 0, 0, 0, 0, 10),       # зөвхөн ирц дээд
        (0, 40, 0, 0, 0, 40),       # зөвхөн лаб дээд
        (0, 0, 10, 0, 0, 10),       # зөвхөн сорил 1 дээд
        (0, 0, 0, 10, 0, 10),       # зөвхөн сорил 2 дээд
        (0, 0, 0, 0, 30, 30),       # зөвхөн шалгалт дээд
    ],
)
def test_total_score_valid(att, lab, quiz1, quiz2, exam, expected):
    assert total_score(att, lab, quiz1, quiz2, exam) == expected


@pytest.mark.parametrize(
    "name, value, expected",
    [
        # Дээд хязгаараас 0.01-ээр бага хүчинтэй утга; бусад бүрэлдэхүүн нь
        # VALID суурь утга (att=5, lab=20, quiz1=5, quiz2=5, exam=15).
        # Хүлээгдэх нийлбэр = бусад дөрвийн нийлбэр + (дээд хязгаар - 0.01).
        pytest.param("att", 9.99, 45 + 9.99, id="att=9.99"),       # 54.99
        pytest.param("lab", 39.99, 30 + 39.99, id="lab=39.99"),    # 69.99
        pytest.param("quiz1", 9.99, 45 + 9.99, id="quiz1=9.99"),   # 54.99
        pytest.param("quiz2", 9.99, 45 + 9.99, id="quiz2=9.99"),   # 54.99
        pytest.param("exam", 29.99, 35 + 29.99, id="exam=29.99"),  # 64.99
    ],
)
def test_total_score_just_below_upper_limit_sum(name, value, expected):
    args = dict(VALID, **{name: value})
    assert total_score(**args) == pytest.approx(expected)


@pytest.mark.parametrize("name, value", ACCEPTED_BOUNDARY_CASES)
def test_total_score_component_boundaries_are_accepted(name, value):
    args = dict(VALID, **{name: value})
    result = total_score(**args)
    assert 0 <= result <= 100
    # Нийлбэр нь бүрэлдэхүүнүүдийн нийлбэртэй тэнцүү байна
    assert result == pytest.approx(sum(args.values()))


@pytest.mark.parametrize("name, value", BELOW_LOWER_CASES)
def test_total_score_below_lower_limit_raises(name, value):
    args = dict(VALID, **{name: value})
    with pytest.raises(ValueError):
        total_score(**args)


# Дээд хязгаараас 0.01-ээр их утга: бүрэлдэхүүн бүрд тусдаа тохиолдол
@pytest.mark.parametrize("name, value", ABOVE_UPPER_PLUS_001_CASES)
def test_total_score_above_upper_limit_by_001_raises(name, value):
    args = dict(VALID, **{name: value})
    with pytest.raises(ValueError):
        total_score(**args)


# Дээд хязгаараас 1-ээр их утга: бүрэлдэхүүн бүрд тусдаа тохиолдол
@pytest.mark.parametrize("name, value", ABOVE_UPPER_PLUS_1_CASES)
def test_total_score_above_upper_limit_by_1_raises(name, value):
    args = dict(VALID, **{name: value})
    with pytest.raises(ValueError):
        total_score(**args)


# Спецификаци: лаб 0-40. 41, 45, 50 нь хүчингүй. Бусад бүрэлдэхүүн дээд
# утгадаа байхад ч ValueError гарна.
@pytest.mark.parametrize("name, value", LAB_ABOVE_40_CASES)
def test_total_score_lab_above_40_raises(name, value):
    args = dict(att=10, lab=40, quiz1=10, quiz2=10, exam=30)
    args[name] = value
    with pytest.raises(ValueError):
        total_score(**args)


@pytest.mark.parametrize(
    "att, lab, quiz1, quiz2, exam",
    [
        (0, 0, 0, 0, 0),
        (5, 20, 5, 5, 15),
        (10, 40, 10, 10, 30),
        (10, 40, 0, 0, 0),
        (0, 0, 10, 10, 30),
    ],
)
def test_total_score_always_between_0_and_100(att, lab, quiz1, quiz2, exam):
    assert 0 <= total_score(att, lab, quiz1, quiz2, exam) <= 100
