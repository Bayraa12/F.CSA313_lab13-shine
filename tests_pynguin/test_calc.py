#  This file was automatically generated using Pynguin.

import pytest
import sys
import calc

calc_ = sys.modules["calc"]


def test_0():
    var_0 = calc_.scholarship(gpa_val=True, credits=0, has_violation=False)
    assert var_0 == 0
    with pytest.raises(ValueError):
        calc_.gpa(scores=[])


def test_1():
    with pytest.raises(ValueError):
        calc_.gpa(scores=b"I\x0fD\xe2>\x83\xa0g\xae\xe3}6\x85O\x0e\x12")


def test_2():
    var_0 = calc_.scholarship(
        gpa_val=False,
        credits=True,
        has_violation={
            "Буруу оролт": 2613.65,
            "F": "D,Шалгалт 0-30 хооронд,Дүнгүй голч бодох боломжгүй",
        },
    )
    assert var_0 == 0


def test_3():
    var_0 = calc_.scholarship(gpa_val=True, credits=0, has_violation=False)
    assert var_0 == 0
    var_73 = calc_.total_score(
        att=var_0, lab=var_0, quiz1=var_0, quiz2=var_0, exam=var_0
    )
    assert var_73 == 0


def test_4():
    var_2 = calc_.letter_grade(score=45)
    assert var_2 == "F"


def test_5():
    with pytest.raises(ValueError):
        calc_.scholarship(
            gpa_val=4, credits=-626, has_violation=complex(-90.80923, 500.45)
        )


def test_6():
    var_0 = calc_.scholarship(
        gpa_val=False,
        credits=True,
        has_violation={
            "Буруу оролт": 2613.65,
            "F": "D,Шалгалт 0-30 хооронд,Дүнгүй голч бодох боломжгүй",
        },
    )
    assert var_0 == 0
    var_44 = calc_.scholarship(gpa_val=var_0, credits=1917.39, has_violation=var_0)
    assert var_44 == 0
    with pytest.raises(ValueError):
        calc_.letter_grade(score=-3667.17)


@pytest.mark.xfail(strict=True)
def test_7():
    var_0 = True
    var_83 = calc_.total_score(
        att=var_0, lab=var_0, quiz1=var_0, quiz2=var_0, exam=var_0
    )
    assert var_83 == 5
    calc_.total_score(att=var_83, lab=var_83, quiz1=var_0, quiz2=var_83, exam=var_83)
    var_85 = str
    var_86 = calc_.scholarship(gpa_val=var_0, credits=var_83, has_violation=calc_.gpa)
    assert var_86 == 0
    var_89 = calc_.gpa(scores=[True, True])
    assert var_89 == pytest.approx(0.0, abs=0.01, rel=0.01)
    calc_.total_score(
        att=var_86,
        lab="Оноо 0-100 хооронд байх ёстой: :B:Буруу оролт",
        quiz1=var_0,
        quiz2=var_0,
        exam=var_85,
    )


def test_8():
    var_0 = calc_.scholarship(gpa_val=True, credits=0, has_violation=False)
    assert var_0 == 0
    var_81 = calc_.total_score(att=3.4, lab=var_0, quiz1=var_0, quiz2=var_0, exam=var_0)
    assert var_81 == pytest.approx(3.4, abs=0.01, rel=0.01)
    var_83 = lambda *args, **kwargs: "rWX4K# D"
    with pytest.raises(ValueError):
        calc_.scholarship(gpa_val=-1520.47, credits=var_83, has_violation=var_83)


def test_9():
    with pytest.raises(ValueError):
        calc_.total_score(
            att=12, lab=(True,), quiz1=object, quiz2=calc_.letter_grade, exam=3762.77
        )


def test_10():
    var_2 = calc_.letter_grade(score=45)
    assert var_2 == "F"
    with pytest.raises(ValueError):
        calc_.scholarship(gpa_val=1539, credits=var_2, has_violation=1207)


@pytest.mark.xfail(strict=True)
def test_11():
    var_0 = calc_.scholarship(gpa_val=3.8, credits=2102, has_violation=())
    assert var_0 == 100
    var_94 = lambda *args, **kwargs: False
    var_97 = calc_.letter_grade(score=var_0)
    assert var_97 == "A"
    calc_.gpa(scores=var_94)


def test_12():
    with pytest.raises(ValueError):
        calc_.total_score(att=-4261.64, lab=list, quiz1=True, quiz2=-821.99, exam=0)


def test_13():
    with pytest.raises(ValueError):
        calc_.total_score(
            att=False,
            lab=-4431.44,
            quiz1=complex(5495.2914838, 629.781),
            quiz2="Дүнгүй голч бодох боломжгүй Ирц 0-10 хооронд Ирц 0-10 хооронд",
            exam=True,
        )


def test_14():
    with pytest.raises(ValueError):
        calc_.gpa(scores=b"Ys\x19\x07\xa7\x08\xd0\x88<\xb6\x11Q\x81y\x80\xe6y\xc6")


def test_15():
    with pytest.raises(ValueError):
        calc_.total_score(
            att=False,
            lab=214.71,
            quiz1=set(),
            quiz2='\nЛаб 13-ын бай модуль — тэтгэлэг, дүнгийн тооцоолол (Лаб 9/11-ийн Java хувилбарын Python порт).\n\nСПЕЦИФИКАЦИ (oracle):\n  letter_grade(score): 90-100 -> "A", 80-89.99 -> "B", 70-79.99 -> "C",\n                       60-69.99 -> "D", 0-59.99 -> "F"; гадуур бол ValueError.\n  gpa(scores):         дүнгүүдийн голч (A=4, B=3, C=2, D=1, F=0);\n                       хоосон жагсаалтад ValueError.\n  scholarship(gpa_val, credits, has_violation):\n                       зөрчилтэй бол 0; gpa>=3.8 ба credits>=15 бол 100;\n                       gpa>=3.4 ба credits>=12 бол 70; gpa>=3.0 бол 50; бусад 0.\n                       gpa 0-4, credits 0+ гадуур бол ValueError.\n  total_score(att, lab, quiz1, quiz2, exam):\n                       Хичээлийн онооны задаргаа: ирц 0-10, лаб 0-40,\n                       сорил тус бүр 0-10, шалгалт 0-30; гадуур бол ValueError.\n                       Буцаах утга ҮРГЭЛЖ 0-100 хооронд байна.\n\nАНХААР: Модульд ЗОРИУДААР суулгасан алдаа бий — аль автомат арга олохыг ажиглана.\n',
            exam="%ktsQ`>SQo\tb",
        )


def test_16():
    var_0 = calc_.scholarship(gpa_val=True, credits=0, has_violation=False)
    assert var_0 == 0


def test_17():
    var_0 = calc_.scholarship(
        gpa_val=False,
        credits=True,
        has_violation={
            "Буруу оролт": 2613.65,
            "F": "D,Шалгалт 0-30 хооронд,Дүнгүй голч бодох боломжгүй",
        },
    )
    assert var_0 == 0
    var_44 = calc_.scholarship(gpa_val=var_0, credits=1917.39, has_violation=var_0)
    assert var_44 == 0
    with pytest.raises(ValueError):
        calc_.total_score(att=var_0, lab=var_44, quiz1=var_44, quiz2=-2207, exam=var_0)


def test_18():
    var_0 = calc_.scholarship(gpa_val=True, credits=0, has_violation=False)
    assert var_0 == 0
    var_70 = dict
    with pytest.raises(ValueError):
        calc_.total_score(
            att=var_0,
            lab=var_0,
            quiz1=1562,
            quiz2=var_0,
            exam={"C": var_70, "Ирц 0-10 хооронд": var_70},
        )


def test_19():
    var_0 = calc_.scholarship(gpa_val=True, credits=0, has_violation=False)
    assert var_0 == 0
    with pytest.raises(ValueError):
        calc_.total_score(att=var_0, lab=var_0, quiz1=var_0, quiz2=432.85, exam=var_0)


def test_20():
    var_0 = calc_.scholarship(gpa_val=True, credits=0, has_violation=False)
    assert var_0 == 0
    var_73 = calc_.total_score(
        att=var_0, lab=var_0, quiz1=var_0, quiz2=var_0, exam=var_0
    )
    assert var_73 == 0
    with pytest.raises(ValueError):
        calc_.total_score(att=var_73, lab=3.4, quiz1=-1644.23, quiz2=var_0, exam=var_0)


def test_21():
    var_85 = calc_.scholarship(gpa_val=3.0, credits=1, has_violation=set())
    assert var_85 == 50


def test_22():
    var_0 = calc_.scholarship(gpa_val=True, credits=0, has_violation=False)
    assert var_0 == 0
    var_81 = calc_.total_score(att=3.4, lab=var_0, quiz1=var_0, quiz2=var_0, exam=var_0)
    assert var_81 == pytest.approx(3.4, abs=0.01, rel=0.01)
    var_83 = calc_.scholarship(gpa_val=var_81, credits=var_81, has_violation=[])
    assert var_83 == 50


def test_23():
    var_0 = True
    with pytest.raises(ValueError):
        calc_.total_score(att=var_0, lab=var_0, quiz1=var_0, quiz2=var_0, exam=-18.04)


def test_24():
    var_0 = False
    with pytest.raises(ValueError):
        calc_.total_score(att=var_0, lab=False, quiz1=var_0, quiz2=var_0, exam=2737.23)


def test_25():
    var_0 = calc_.scholarship(gpa_val=3.8, credits=2102, has_violation=())
    assert var_0 == 100


def test_26():
    var_0 = calc_.scholarship(gpa_val=True, credits=0, has_violation=False)
    assert var_0 == 0
    var_81 = calc_.total_score(att=3.4, lab=var_0, quiz1=var_0, quiz2=var_0, exam=var_0)
    assert var_81 == pytest.approx(3.4, abs=0.01, rel=0.01)
    var_83 = calc_.scholarship(gpa_val=var_81, credits=var_81, has_violation=[])
    assert var_83 == 50
    var_85 = calc_.scholarship(gpa_val=var_81, credits=var_83, has_violation=False)
    assert var_85 == 70
