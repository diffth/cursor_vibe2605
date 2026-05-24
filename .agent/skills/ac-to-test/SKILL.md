---
name: ac-to-test
description: >
  BACKLOG.md의 AC 항목을 pytest-playwright 테스트 코드로 변환한다.
  DESIGN.md(Intellect Professional) 토큰 게이트(AC-*.D) 포함.
---

## Instructions

### 1. 파일 공통 헤더 (모든 테스트 파일 상단에 필수 포함)

```python
import os
from dotenv import load_dotenv
from playwright.sync_api import Page, expect

load_dotenv()
BASE_URL = os.getenv("BASE_URL", "http://localhost:5000")
```

### 2. AC 유형별 `expect(...)` 단언

| AC 유형 | 단언 |
|---|---|
| URL 이동 | `expect(page).to_have_url(f"{BASE_URL}/quiz")` |
| 텍스트 노출 | `expect(page.get_by_text("문제 1 / 5")).to_be_visible()` |
| 요소 상태 | `expect(locator).to_be_disabled()` / `.to_be_enabled()` |
| 요소 노출 | `expect(locator).to_be_visible()` |
| CSS 속성 | `expect(locator).to_have_css("background-color", "rgb(...)") ` |

### 3. locator 우선순위
`get_by_role` > `get_by_label` > `get_by_placeholder` > `get_by_test_id` > `get_by_text`

### 4. 파일명 규칙
`tests\test_{us_id}.py` — 각 테스트는 독립 실행 가능해야 한다.

### 5. 프로젝트 공통 헬퍼 (재사용)

```python
def login(page: Page, name: str = "홍길동", password: str = "1111"):
    """로그인 후 /quiz로 진입"""
    page.goto(f"{BASE_URL}/")
    page.get_by_placeholder("이름을 입력하세요").fill(name)
    page.get_by_placeholder("비밀번호를 입력하세요").fill(password)
    page.get_by_role("button", name="문제풀기").click()
    expect(page).to_have_url(f"{BASE_URL}/quiz")

def complete_quiz(page: Page, answer: str = "a"):
    """5문제 모두 동일 답으로 완료 후 /result 진입"""
    login(page)
    for i in range(4):
        page.locator("input[type='radio']").first.click()
        page.get_by_role("button").filter(has_text="다음 문제").click()
    page.locator("input[type='radio']").first.click()
    page.get_by_role("button", name="결과 보기 ✓").click()
    expect(page).to_have_url(f"{BASE_URL}/result")
```

### 6. DESIGN 토큰 게이트 AC (AC-*.D) 테스트 패턴

```python
def test_ac_design_card_style(page: Page):
    """AC-*.D: 카드가 DESIGN.md 토큰(#ffffff bg, 8px radius)으로 렌더링"""
    page.goto(f"{BASE_URL}/")
    card = page.locator(".ip-card").first
    expect(card).to_have_css("background-color", "rgb(255, 255, 255)")
    expect(card).to_have_css("border-radius", "8px")

def test_ac_design_primary_button(page: Page):
    """AC-*.D: Primary 버튼 #334195 배경"""
    page.goto(f"{BASE_URL}/")
    btn = page.get_by_role("button", name="문제풀기")
    expect(btn).to_have_css("background-color", "rgb(51, 65, 149)")
```

### 7. 파일시스템 검증 (playwright 범위 외 — `assert` 허용)

```python
import json, pathlib

def test_result_appended():
    path = pathlib.Path("results/홍길동.json")
    before = len(json.loads(path.read_text(encoding="utf-8"))) if path.exists() else 0
    # ... 퀴즈 완료 ...
    after = len(json.loads(path.read_text(encoding="utf-8")))
    assert after == before + 1, f"append 실패: {before} → {after}"
```

---

## Constraints

- AC에 URL / 텍스트 / 요소 상태 기준이 없으면 구현 전 질문
- CSS 셀렉터 임의 추측 금지 — 사용 시 `# ⚠️ CSS 셀렉터 추측` 주석 명시
- playwright UI 단언: `assert` / `is_visible()` 직접 사용 금지 → 반드시 `expect()` 사용
- 파일시스템 / JSON 내용 검증은 `assert` 허용
- DESIGN 토큰 게이트 AC(AC-*.D)는 `to_have_css()` 사용; RGB 변환값 사용
  - `#334195` → `rgb(51, 65, 149)`
  - `#2D8A5B` → `rgb(45, 138, 91)`
  - `#C23934` → `rgb(194, 57, 52)`
  - `#F4F4F4` → `rgb(244, 244, 244)`
  - `#ffffff` → `rgb(255, 255, 255)`
- 생성 후 실행 명령까지 제안:
  ```powershell
  .venv\Scripts\python -m pytest tests\test_us01.py -v
  ```
