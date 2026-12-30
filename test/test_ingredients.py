import pytest

from claimrag.ingredients import build_index, parse_ingredients, resolve

ROWS = [
    {
        "standard": "나이아신아마이드",
        "english": "Niacinamide",
        "aliases": "비타민B3|니코틴아마이드",
    },
    {"standard": "글리세린", "english": "Glycerin", "aliases": ""},
]


def test_쉼표로_나눈다():
    assert parse_ingredients("정제수, 글리세린,판테놀") == [
        "정제수",
        "글리세린",
        "판테놀",
    ]


def test_이름_속_쉼표는_지킨다():
    assert parse_ingredients("정제수, 1,2-헥산다이올, 글리세린") == [
        "정제수",
        "1,2-헥산다이올",
        "글리세린",
    ]


def test_빈_항목은_버린다():
    assert parse_ingredients("정제수,, 글리세린, ") == ["정제수", "글리세린"]


def test_다른_이름을_표준명으로_바꾼다():
    index = build_index(ROWS)
    assert resolve(" niacinamide ", index) == "나이아신아마이드"
    assert resolve("비타민b3", index) == "나이아신아마이드"
    assert resolve("글리세린", index) == "글리세린"


def test_모르면_None():
    index = build_index(ROWS)
    assert resolve("없는성분", index) is None
    assert resolve("", index) is None


def test_한_이름이_두_성분을_가리키면_에러():
    bad = {"standard": "다른성분", "english": "Other", "aliases": "비타민B3"}
    with pytest.raises(ValueError):
        build_index(ROWS + [bad])
