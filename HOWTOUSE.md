# How to use Pytest

`pytest`는 Python으로 작성한 코드가 의도한 대로 동작하는지 자동으로 검증해주는 테스트 프레임워크 <br>

## pytest의 핵심 원리
1. 테스트 함수
- `test-`로 시작하는 함수가 pytest가 실행할 테스트 대상

2. assert
- 기대와 같으면 PASSED
- 기대와 다르면 FAILED

3. 테스트 실행
- pip install pytest (pytest 설치)
- pytest --version (pytest version 확인)

| 대상 | 파일명 또는 함수명 |
| --- | ------------- |
| 테스트 파일 | `test_*.py` |
| 테스트 함수 | `test_*()` |
| 테스트 클래스 | `Test*` |

`python -m pytest test/test_text.py -v`로 실행

| 명령어 | 기능 |
| ----- | --- |
| `pytest` | 전체 테스트 실행 |
| `pytest -v` | 상세 테스트 결과 |
| `pytest test/` | test 폴더 전체 실행 |
| `pytest test/test_text.py` | 특정 파일 실행 |
| `pytest -x` | 첫 번째 실패에서 중단 |
| `pytest -q` | 간략한 결과 출력 |
| `pytest --collect-only` | 실행하지 않고 테스트 수집 결과 확인 |

