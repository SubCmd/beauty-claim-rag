import csv
from collections import Counter
from pathlib import Path

LABELS = {"가능", "위험", "판단 불가"}

# 경로 설정
BASE_DIR = Path(__file__).resolve().parent.parent
DATA_PATH = BASE_DIR / "data" / "claim.csv"

# dev와 test 차이?
# dev : 보면서 고치는 연습문제
# test : 고칠 때 보지 않는 시험문제


def load():
    with open(DATA_PATH, encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def test_문구가_50개_이상이다():
    assert len(load()) >= 50


def test_같은_문구가_없다():
    claims = [row["claim"].strip() for row in load()]
    assert len(claims) == len(set(claims))


def test_dev와_test에_라벨마다_3개_이상_있다():
    counts = Counter((row["split"], row["label"]) for row in load())
    for split in ("dev", "test"):
        for label in LABELS:
            assert counts[(split, label)] >= 3, f"{split}의 {label}이 부족합니다"
