import re


def parse_ingredients(text: str) -> list[str]:
    """전성분 문자열을 성분 이름 목록으로 나눈다."""
    # 1. 숫자 사이에 있는 쉼표를 제외한 나머지 쉼표를 분리 조건으로 정의
    pattern = r"(?<!\d),|,(?!\d)"

    # 2. 정규표현식을 기준으로 문자열 분리
    parts = re.split(pattern, text)

    # 3. 앞뒤 공백 제거 및 빈 문자열 제외
    return [part.strip() for part in parts if part.strip()]


# python -m pytest test/test_ingredients.py -v -k "쉼표 or 빈_항목"


def build_index(rows):
    """표준명, 영문명, 이명을 모두 열쇠로 하는 {이름: 표준명} 사전을 만든다."""

    # 1. 빈 딕셔너리 생성
    index = {}

    # 2. 성분 데이터 순회
    for row in rows:
        standard = row["standard"]
        english = row["english"]
        aliases = row["aliases"].split("|")

        # 3. 모든 이름을 하나의 리스트로 합치기
        names = [standard, english] + aliases

        # 4. 각각의 이름 순회
        for name in names:
            # 5. 공백 제거 및 소문자 변환
            key = name.strip().lower()

            # 6. 빈 문자열 제외
            if not key:
                continue

            # 7. 이름 충돌 검사
            if key in index and index[key] != standard:
                raise ValueError(f"성분 이름 충돌: {key}")

            # 8. 딕셔너리에 등록
            index[key] = standard

    # 9. 완성된 딕셔너리 반환
    return index


# python -m pytest test/test_ingredients.py -v -k "두_성분"


def resolve(name, index):
    """표준명을 돌려준다. 모르면 None."""
    raise NotImplementedError
