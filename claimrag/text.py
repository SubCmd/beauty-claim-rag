def normalize_text(text: str) -> str:
    """앞 뒤 공백을 지우고, 연속된 공백을 한 칸으로 줄인다."""
    result = " ".join(text.split())
    return result
