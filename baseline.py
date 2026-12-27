import csv
import sys
from pathlib import Path

from claimrag.metrics import precision_recall
from claimrag.text import normalize_text

# 금지어
BANNED = ["재생", "치료"]  # 내 라벨링 기준을 보고 직접 늘리기

# 경로 설정
BASE_DIR = Path(__file__).resolve().parent
DATA_PATH = BASE_DIR / "data" / "claim_relabel.csv"


def predict(claim: str) -> str:
    """금지어가 하나라도 있으면 "위험", 없으면 "가능"."""

    for word in BANNED:
        if word in claim:
            return "위험"

    return "가능"


with open(DATA_PATH, encoding="utf-8-sig", newline="") as f:
    rows = list(csv.DictReader(f))

split = sys.argv[1] if len(sys.argv) > 1 else "dev"
rows = [row for row in rows if row["split"] == split]

actual = [row["label"] for row in rows]
predicted = [predict(normalize_text(row["claim"])) for row in rows]
precision, recall = precision_recall(actual, predicted, "위험")
print(f"문구 {len(rows)}개 | 정밀도 {precision:.2f} | 재현율 {recall:.2f}")

if split == "dev":
    for row, guess in zip(rows, predicted):
        if row["label"] != guess:
            print(f"틀림: {row['claim']} | 정답 {row['label']} | 예측 {guess}")
