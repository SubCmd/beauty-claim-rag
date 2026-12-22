from locale import normalize
from claimrag.text import nomrmalize_text

def text_공백을_한_칸으로_줄인다():
    assert normalize_text("  수분  크림\n추천") == "수분 크림 추천"

def test_공백만_있으면_빈_문자열():
    assert normalize_test("   ") == ""