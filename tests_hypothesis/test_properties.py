import pytest
from hypothesis import example, given, strategies as st

import calc


SCORE_LIMITS = {"att": 10, "lab": 40, "quiz1": 10, "quiz2": 10, "exam": 30}
valid_components = st.fixed_dictionaries(
    {field: st.integers(min_value=0, max_value=limit) for field, limit in SCORE_LIMITS.items()}
)
valid_scores = st.lists(st.integers(min_value=0, max_value=100), min_size=1, max_size=20)
valid_gpa = st.floats(min_value=0, max_value=4)


@given(score=st.floats(min_value=0, max_value=100))
def test_letter_grade_returns_known_grade(score):
    assert calc.letter_grade(score) in {"A", "B", "C", "D", "F"}


@given(scores=valid_scores)
def test_gpa_stays_in_range(scores):
    assert 0 <= calc.gpa(scores) <= 4


@given(scores=valid_scores)
def test_gpa_is_invariant_under_reversal(scores):
    assert calc.gpa(scores) == calc.gpa(scores[::-1])


@given(
    first_gpa=valid_gpa,
    second_gpa=valid_gpa,
    credits=st.integers(min_value=0),
    has_violation=st.booleans(),
)
def test_scholarship_does_not_decrease_as_gpa_rises(
    first_gpa, second_gpa, credits, has_violation
):
    lower_gpa, higher_gpa = sorted((first_gpa, second_gpa))
    assert calc.scholarship(lower_gpa, credits, has_violation) <= calc.scholarship(
        higher_gpa, credits, has_violation
    )


@given(scores=valid_components)
def test_total_score_stays_in_range_for_valid_components(scores):
    assert 0 <= calc.total_score(**scores) <= 100


@pytest.mark.parametrize(
    ("component", "side"),
    [
        ("att", "below"),
        ("att", "above"),
        ("lab", "below"),
        pytest.param(
            "lab",
            "above",
            marks=pytest.mark.xfail(
                strict=True,
                raises=pytest.fail.Exception,
                reason="total_score нь 40-өөс их лабораторийн оноонд ValueError өгөхгүй байна",
            ),
        ),
        ("quiz1", "below"),
        ("quiz1", "above"),
        ("quiz2", "below"),
        ("quiz2", "above"),
        ("exam", "below"),
        ("exam", "above"),
    ],
)
@given(scores=valid_components, distance=st.integers(min_value=1, max_value=20))
@example(scores={"att": 0, "lab": 0, "quiz1": 0, "quiz2": 0, "exam": 0}, distance=1)
def test_total_score_rejects_one_invalid_component(component, side, scores, distance):
    invalid_score = -distance if side == "below" else SCORE_LIMITS[component] + distance
    invalid_scores = {**scores, component: invalid_score}

    with pytest.raises(ValueError):
        calc.total_score(**invalid_scores)
