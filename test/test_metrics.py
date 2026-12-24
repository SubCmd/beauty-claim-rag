import pytest

from claimrag.metrics import precision_recall


def test_손으로_계산한_값과_같다():
    actual = ["위험", "위험", "가능", "가능"]
    predicted = ["위험", "가능", "위험", "위험"]
    precision, recall = precision_recall(actual, predicted, "위험")
    assert precision == pytest.approx(1 / 3)
    assert recall == pytest.approx(1 / 2)


def test_분모가_0이면_0():
    assert precision_recall(["가능"], ["가능"], "위험") == (0.0, 0.0)


def test_길이가_다르면_에러():
    with pytest.raises(ValueError):
        precision_recall(["가능"], [], "위험")
