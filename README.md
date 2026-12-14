# Лаборатори 13 — Автомат тест үүсгэлт

Оюутан С. Энхбаяр /B232270153/

Энэ лабораторид Pynguin, Hypothesis, вэбийн GPT‑6.2 болон Claude Sonnet 5.5-ын тестүүдийг ижил `calc.py` модуль дээр харьцуулна. Тестийн хүлээгдэж буй үр дүнг `calc.py`-ийн толгойн docstring дахь спецификациар тогтооно.

## Ашигласан орчин

WSL2, Ubuntu 24.04.3 LTS дээр ажиллуулсан. Доорх нь `python3 --version` болон `pip freeze | grep -iE 'pynguin|hypothesis|pytest|mutmut'` командын гаралт.

```text
Python 3.12.3
hypothesis==6.170.36
mutmut==3.10.0
pynguin==0.48.0
pytest==8.4.2
pytest-cov==7.1.0
```

## WSL дээр орчин бэлдэх

Репогийн үндсэн хавтсаас ажиллуулна.

```bash
python3 -m venv ~/.venvs/fcsa313-lab13-shine
source ~/.venvs/fcsa313-lab13-shine/bin/activate
python -m pip install -r requirements.txt
python -c "import calc; print(calc.letter_grade(95))"
```

Сүүлийн команд `A` хэвлэнэ.

## A. Pynguin — хайлтад суурилсан тест үүсгэлт

WSL дээр Pynguin 0.48.0-оор 60 секундын хайлтын хязгаар тавьж `tests_pynguin/test_calc.py` үүсгэсэн. Хайлтын үеэр зарим дуудлага хугацаа хэтэрсэн тухай анхааруулга гарсан. Үүсгэлт дуусаж, хадгалсан багцыг pytest-ээр ажиллуулсан. [Үүсгэлтийн бүтэн лог](results/pynguin-run.txt)

```bash
source ~/.venvs/fcsa313-lab13-shine/bin/activate
set -o pipefail
mkdir -p results
export PYNGUIN_DANGER_AWARE=1
pynguin --project-path . --module-name calc --output-path tests_pynguin --maximum-search-time 60 2>&1 | tee results/pynguin-run.txt
pytest tests_pynguin -rx --cov=calc --cov-branch --cov-report=term-missing --cov-report=json:results/cov-pynguin.json 2>&1 | tee results/pytest-pynguin.txt
python covpct.py results/cov-pynguin.json 2>&1 | tee results/covpct-pynguin.txt
```

Pytest **27 тест** цуглуулж, **25 давсан, 2 xfailed** гэж бүртгэсэн. `covpct.py`-ийн хэмжилтээр мөрийн хамралт **39/39 (100.0%)**, салааны хамралт **30/30 (100.0%)** гарсан. [Pytest-ийн бүтэн лог](results/pytest-pynguin.txt) · [Хамралтын JSON](results/cov-pynguin.json) · [Хувь тооцсон гаралт](results/covpct-pynguin.txt)

### Үүссэн тестийн ажиглалт

- `test_0` нь `gpa([])` дуудахад `ValueError` гарахыг шалгасан. Мөн өмнөх дуудлагаар `scholarship()`-ийн ажиглагдсан 0 утгыг `assert` хийсэн.
- `test_4` нь `letter_grade(45)` дуудлагын гаралтыг `"F"` гэж шалгасан. 45 нь F дүнгийн муж доторх утга учраас энэ шалгалт ердийн тохиолдлын зан төлөвийг хадгална.
- `test_26` нь нэг дуудлагын гаралтыг дараагийн функцийн оролт болгож, төгсгөлд `scholarship()` 70 буцаахыг шалгасан. Ийм холбоотой дуудлага нь хэд хэдэн кодын замыг нэг тестэд хамруулсан.

Pynguin одоогийн гаралт, exception-ийг тэмдэглэж, дараа өөрчлөгдсөн эсэхийг шалгах regression assertion үүсгэсэн. Спецификациас бичсэн тестэд оролтыг яагаад сонгосон болон тухайн зааг дээр ямар үр дүн шаардагдахыг зориуд тодорхойлдог.

### Xfail ба суулгасан алдаа

Pynguin `test_7`, `test_11`-д `xfail(strict=True)` өөрөө тавьсан. `--runxfail`-ээр тусад нь ажиллуулахад `test_7` лабораторийн оноонд тэмдэгт мөр дамжуулж, `test_11` нь `gpa()`-д функц дамжуулсан тул хоёулаа `TypeError` гаргасан. [Xfail шалтгааны лог](results/pytest-pynguin-xfail-reasons.txt)

Энэ гүйлтэд Pynguin лабораторийн онооны дээд хязгаарын суулгасан алдааг илрүүлээгүй. Хамралт 100.0% гэдэг нь хэмжсэн бүх мөр, салаа ажилласныг харуулж байна. Лабораторийн оноо 40-өөс ялимгүй давахад `ValueError` гарах ёстой гэсэн заагийн шалгалт үүссэн багцад байгаагүй.

## B. Hypothesis — шинж чанарт суурилсан тест

Эхлээд зургаан шинж чанар бичиж, туршилтын оролтыг Hypothesis-оор үүсгэсэн.

| Төрөл | Шалгасан шинж чанар |
| --- | --- |
| Гаралтын олонлог | `letter_grade` хүчинтэй оноонд A, B, C, D, F-ийн аль нэгийг буцаана. |
| Муж | `gpa` нь 0–4 хооронд байна. |
| Метаморф | Онооны жагсаалтыг урвуулахад `gpa` өөрчлөгдөхгүй. |
| Монотон | Кредит, зөрчлийн төлөв ижил үед голч нэмэгдэхэд `scholarship` буурахгүй. |
| Инвариант | Хүчинтэй бүрэлдэхүүн онооны нийлбэр 0–100 хооронд байна. |
| Алдааны гэрээ | `total_score` аль нэг талбарын утга мужаас гарвал `ValueError` өгнө. |

Ирц, лаборатори, сорил 1, сорил 2, шалгалт гэсэн таван талбар бүрд доод ба дээд заагийг тусад нь шалгасан. Сонгосон талбарын утгыг хязгаараас 1–20 нэгжээр давуулж, бусад дөрвөн талбарыг хүчинтэй мужаас үүсгэсэн.

### B1. Анхны гүйлт ба сөрөг жишээ

```bash
source ~/.venvs/fcsa313-lab13-shine/bin/activate
set -o pipefail
pytest tests_hypothesis 2>&1 | tee results/hypothesis-bug.txt
```

Анхны гүйлтэд **14 тохиолдол давж, 1 тохиолдол унасан**. Hypothesis дараах жишээ хүртэл багасгасан. [Анхны гүйлтийн бүтэн лог](results/hypothesis-bug.txt)

```text
Failed: DID NOT RAISE <class 'ValueError'>
Failing test case: test_total_score_rejects_one_invalid_component(
    component='lab',
    side='above',
    scores={'att': 0,
        'lab': 0,
        'quiz1': 0,
        'quiz2': 0,
        'exam': 0},  # or any other generated value
    distance=1,
)
```

Тест `distance=1`-ийг лабораторийн дээд хязгаар 40 дээр нэмж, `total_score(0, 41, 0, 0, 0)` гэж дуудсан. Спецификациар `ValueError` гарах ёстой. Уг дуудлагыг WSL дээр тусад нь ажиллуулахад 41 буцаасан. Эх кодын шалгалт дээд хязгаарыг 50 гэж хэрэглэснээр 41 оноог хүлээн авч байна. [Дуудлагын бодит гаралт](results/hypothesis-counterexample.txt)

### B2. Сөрөг жишээг тогтоосон нь

B1-д багасгасан жишээг `@example`-д хүчинтэй суурь оноонуудыг 0, хязгаараас хэтрэх зайг 1 гэж тогтоон хадгалсан. Лабораторийн дээд заагийн тохиолдолд энэ жишээ `lab=41` болж ажиллана. `xfail(strict=True)` тэмдэглэгээг зөвхөн `lab-above` тохиолдолд тавьсан. Код засагдаж уг шалгалт давбал pytest `XPASS`-ыг алдаа гэж үзнэ.

`--runxfail`-ээр уг тохиолдлыг тусад нь ажиллуулахад Hypothesis `Failing explicit example` гэж хэвлэж, хадгалсан жишээ `ValueError` гараагүйг шууд илрүүлсэн. [Тогтмол жишээний лог](results/hypothesis-explicit-example.txt)

```bash
source ~/.venvs/fcsa313-lab13-shine/bin/activate
set -o pipefail
pytest tests_hypothesis -rx --cov=calc --cov-branch --cov-report=term-missing --cov-report=json:results/cov-hypothesis.json 2>&1 | tee results/pytest-hypothesis.txt
python covpct.py results/cov-hypothesis.json 2>&1 | tee results/covpct-hypothesis.txt
```

Эцсийн гүйлтэд **14 тохиолдол давж, 1 нь `xfailed`** гарсан. Мөрийн хамралт **36/39 (92.3%)**, салааны хамралт **27/30 (90.0%)** байв. [Pytest-ийн бүтэн лог](results/pytest-hypothesis.txt) · [Хамралтын JSON](results/cov-hypothesis.json) · [Хувь тооцсон гаралт](results/covpct-hypothesis.txt)
