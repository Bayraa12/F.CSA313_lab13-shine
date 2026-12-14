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

## C. LLM — GPT‑6.2 ба Claude Sonnet 5.5

Вэбийн GPT‑6.2 (AI 1) болон Claude Sonnet 5.5 (AI 2) тус бүрд docstring-тэй `calc.py` болон ижил эхний prompt өгсөн. Загварын нэр, огноо, эхний болон давталтын prompt-ыг хадгалсан. [GPT‑6.2-ын prompt](prompts/ai1.md) · [Claude Sonnet 5.5-ын prompt](prompts/ai2.md)

### Анхны гүйлт ба засварын бүртгэл

GPT‑6.2-ын эхний багцад **85 тест давж, 2 унасан**. Claude-ийн эхний багцад **103 тест давж, 2 унасан**. Хоёул 39/39 мөр, 30/30 салаа хамарсан. Дөрвөн уналт нь `total_score` лабораторийн оноо 40-өөс их үед `ValueError` өгөх ёстой гэсэн нэг шаардлагыг илрүүлсэн. [GPT-ийн анхны лог](results/pytest-ai1-initial.txt) · [Claude-ийн анхны лог](results/pytest-ai2-initial.txt)

| Үе ба багц | Тест, алдааны мөр | Алдаа хаана байсан | Авсан арга хэмжээ |
| --- | --- | --- | --- |
| Анхны GPT‑6.2 | `test_total_score_invalid[lab-above-max]`, `[lab-50-total-over-100]`, 222-р мөр | `calc.py` 41 ба 50 утгад `ValueError` өгөөгүй | Хоёр шалгалтыг `xfail(strict=True)`-ээр хадгалсан. |
| Анхны Claude | `test_total_score_above_upper_limit_raises[lab-0-40]` ба `test_total_score_lab_above_40_raises`, 196, 203-р мөр | `calc.py` 40.01 ба 41 утгад `ValueError` өгөөгүй | Унасан параметр болон доголдлын тестийг `xfail(strict=True)` гэж тэмдэглэсэн. |
| Давталтын GPT‑6.2 | `test_total_score_invalid` дэх `lab-above-max`, `lab-50-total-over-100`, `lab-max-plus-0.01`, 289-р мөр | `calc.py` 41, 50, 40.01 утгыг хүлээж авсан | Гурван параметрт `xfail(strict=True)` тавьсан. |
| Давталтын Claude | `test_total_score_just_below_upper_limit_sum`-ийн `parametrize`. Хоёр нэр, гурван утга гэж pytest цуглуулах үед мэдэгдсэн. | AI-ийн үүсгэсэн тестэд `expected` нэр орхигдсон | Декораторыг `"name, value, expected"` болгож зассан. |
| Давталтын Claude, параметр зассаны дараа | `test_total_score_above_upper_limit_by_001_raises`, `test_total_score_above_upper_limit_by_1_raises`, `test_total_score_lab_above_40_raises`, 238, 246, 256-р мөр | `calc.py` 40.01, 41 болон бусад онооны дээд утгатай 41, 45, 50-д `ValueError` өгөөгүй | Таван тохиолдлыг `xfail(strict=True)`-ээр хадгалсан. |

Бусад бүрэлдэхүүнийг дээд утгад өгөхөд `lab=41`, `45`, `50` нь 101, 105, 110 буцаасан. `xfail`-ийг зөвхөн тохирох `ValueError` гараагүй уналтад хязгаарласан. [Давталтын түүхий GPT лог](results/pytest-ai1-iteration-raw.txt) · [Claude-ийн цуглуулалтын алдаа](results/pytest-ai2-iteration-raw.txt) · [Claude-ийн засварын дараах улаан гүйлт](results/pytest-ai2-iteration-fixed.txt) · [Дуудлагын бодит гаралт](results/ai-iteration-counterexamples.txt)

### Хамралтад тулгуурласан давталт

Дутуу мөр, салаа байгаагүй тул бодит 100.0%-ийн хэмжилтийг хоёр AI тус бүрд нь өгч, дээд хязгаарын өмнөх болон дараах утгын шалгалтыг сайжруулахыг хүссэн. GPT таван бүрэлдэхүүнд заагийн хоёр талын нийт арван тохиолдол нэмсэн. Claude давталтад байсан оролтуудыг тусдаа pytest тохиолдол болгож, дээд хязгаараас ялимгүй бага утгын нийлбэрийг шалгасан.

| Загвар | Давталтын өмнө | Давталтын дараа | Мөрийн хамралт | Салааны хамралт |
| --- | ---: | ---: | ---: | ---: |
| GPT‑6.2 | 85 давсан, 2 xfailed | 94 давсан, 3 xfailed | 39/39 (100.0%) → 39/39 (100.0%) | 30/30 (100.0%) → 30/30 (100.0%) |
| Claude Sonnet 5.5 | 103 давсан, 2 xfailed | 122 давсан, 5 xfailed | 39/39 (100.0%) → 39/39 (100.0%) | 30/30 (100.0%) → 30/30 (100.0%) |

Мөр, салааны хамралтын өөрчлөлт хоёуланд нь 0 нэгж. Давталтаар заагийн нэмэлт тохиолдлууд шалгагдсан бөгөөд хоёр багцыг хамтад нь ажиллуулахад **216 тест давж, 8 xfailed** гарсан. [GPT-ийн өмнөх JSON](results/cov-ai1-before.json) · [GPT-ийн дараах JSON](results/cov-ai1-after.json) · [Claude-ийн өмнөх JSON](results/cov-ai2-before.json) · [Claude-ийн дараах JSON](results/cov-ai2-after.json) · [Хамтарсан гүйлт](results/pytest-ai-combined.txt)

```bash
source ~/.venvs/fcsa313-lab13-shine/bin/activate
set -o pipefail
pytest tests_ai1 -rx --cov=calc --cov-branch --cov-report=term-missing --cov-report=json:results/cov-ai1-after.json 2>&1 | tee results/pytest-ai1-after.txt
pytest tests_ai2 -rx --cov=calc --cov-branch --cov-report=term-missing --cov-report=json:results/cov-ai2-after.json 2>&1 | tee results/pytest-ai2-after.txt
python covpct.py results/cov-ai1-after.json
python covpct.py results/cov-ai2-after.json
```

## Харьцуулалт ба дүгнэлт

Мөр ба салааны хамралтыг багц тус бүрийн `results/` дахь JSON тайлангаас тооцсон. AI-ийн мөрүүдэд давталтын дараах хэмжилт орсон.

| Арга | Line % | Branch % | Суулгасан алдааг илрүүлсэн үү? |
| --- | ---: | ---: | --- |
| Pynguin | 39/39 (100.0%) | 30/30 (100.0%) | Үгүй |
| Hypothesis | 36/39 (92.3%) | 27/30 (90.0%) | Тийм, багасгасан жишээ `lab=41` |
| Вэбийн GPT‑6.2 | 39/39 (100.0%) | 30/30 (100.0%) | Тийм, эцсийн багцад 3 тохиолдол |
| Claude Sonnet 5.5 | 39/39 (100.0%) | 30/30 (100.0%) | Тийм, эцсийн багцад 5 тохиолдол |

### Дүгнэлт

Pynguin энэ гүйлтэд 39 мөр, 30 салааг бүгдийг ажиллуулсан бөгөөд лабораторийн онооны дээд заагийн алдаа илрээгүй. Одоогийн гаралтыг хадгалсан assertion-ууд хуучин кодын зан төлөв өөрчлөгдсөн эсэхийг шалгахад тохиромжтой санагдсан. Hypothesis 92.3% мөр, 90.0% салаа хамарч, сөрөг жишээг `lab=41` хүртэл багасгасан. Бусад оноог хүчинтэй байлгаж, нэг талбарыг мужаас гадуур шалгах арга нь оноо, тэтгэлэг зэрэг тодорхой дүрэмтэй тооцоололд хэрэгтэй байлаа.

GPT‑6.2 болон Claude Sonnet 5.5-ын эцсийн багцууд энэ нэг доголдлыг тус тус гурав, таван тохиолдлоор илрүүлсэн. Давталтын дараа хамралт 100.0% хэвээр гарч, дээд заагийн хоёр талд бутархай оролт шалгах тохиолдлууд нэмэгдсэн. Лекц 13-т гарсан шиг шаардлага нь docstring-д тодорхой байвал шинэ функцийн эхний тестийн багцыг LLM-ээр бэлдүүлж, үр дүнг спецификацитай тулгаж болно.

Лекц 9-ийн хамралтын тайлбараар `lab=-1` өгөхөд алдааны салаа ажиллана, тэгээд дээд заагийг тусад нь шалгахдаа `lab=41`-д `ValueError` хүлээнэ. Лекц 11-ийн мутацийн тестийн аргаар ийм хязгаарыг зориуд өөрчлөөд тест унах эсэхийг шалгаж, багцын алдаа илрүүлэх чадварыг үнэлж болно.

### Шинэ clone-ийн шалгалт

GitHub-аас `a0e83d6` commit-ийг шинээр clone хийж, WSL Ubuntu 24.04.3 LTS дээр Python 3.12.3-ын цэвэр venv-д `requirements.txt`-ийн багцуудыг суулгасан. `pytest -ra` 266 тест цуглуулж, **255 давсан, 11 xfailed** гэж бүртгэсэн. [Шинэ clone-ийн бүтэн лог](results/pytest-clean-clone.txt)
