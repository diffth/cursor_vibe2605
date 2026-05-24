# RUN-BACKLOG
> 입력: PRD.md + DESIGN.md (Intellect Professional) + RULES.md + BACKLOG.md
> 생성 기준: 지침_개발.md v9.0.1

description: Phase 0(가상환경) → Phase 1(문서 분석) → Phase 2(구현) → Phase 3(체크리스트) → Phase 4(QA·최종 보고)
실행 환경: Windows PowerShell

---

## 🚨 Phase 0 — 가상환경 구축 (절대 생략 불가 / 가장 먼저 실행)

> activate.bat 사용 금지. 모든 명령은 `.venv\Scripts\python` 직접 경로로만 실행한다.

0-1. `setup.bat`가 없으면 아래 내용으로 즉시 생성한다.

```bat
@echo off
chcp 65001 > nul
if exist .venv (
    echo [INFO] 기존 .venv 사용
    goto install_step
)
echo [1/4] 가상환경 생성 중...
python -m venv .venv
if errorlevel 1 (echo [ERROR] 가상환경 생성 실패. & pause & exit /b 1)
:install_step
echo [2/4] pip 업그레이드 중...
.venv\Scripts\python -m pip install --upgrade pip
echo [3/4] 패키지 설치 중...
.venv\Scripts\python -m pip install -r requirements.txt
echo [4/4] QA 패키지 및 Playwright 설치 중...
.venv\Scripts\python -m pip install pytest pytest-playwright python-dotenv
.venv\Scripts\python -m playwright install chromium
echo. & echo 세팅 완료.
echo   앱 실행  : .venv\Scripts\python app.py
echo   테스트   : .venv\Scripts\python -m pytest tests\ -v
pause
```

0-2. `setup.bat` 실행 (CMD 창에서 실행)

0-3. 설치 검증:
```powershell
.venv\Scripts\python -c "import flask; print('flask OK')"
```
실패 시 `.venv` 폴더 삭제 후 재시도

이후 모든 명령 규칙:

| 용도 | 명령 |
|---|---|
| Python / pip / pytest | `.venv\Scripts\python` / `-m pip` / `-m pytest` |
| 앱 실행 | `.venv\Scripts\python app.py` |

---

## Phase 1 — 문서 분석

1. 다음 파일을 순서대로 읽는다:
   - `docs\PRD.md` — 서비스 정의·화면·완료 기준
   - `DESIGN.md` (또는 `stitch\intellect_professional\DESIGN.md`) — 색상·타이포·컴포넌트 토큰
   - `docs\RULES.md` — 금지·코드 규칙·검증 게이트(DESIGN 토큰 게이트 포함)
   - `docs\BACKLOG.md` — US-01~07 / AC 목록
   - `.agent\rules\RULES.md` — 에이전트 규칙 로드
   - `.agent\skills\ac-to-test\SKILL.md` — 테스트 변환 스킬 로드

2. US·AC 목록과 구현 순서 확정:
   ```
   US-07(환경) → US-01(로그인) → US-06(접근 차단) →
   US-02(문제 출제) → US-03(응답 처리) → US-04(결과 저장) → US-05(재도전)
   ```

3. 모호한 부분은 사용자에게 질문

---

## Phase 2 — 구현

### 2-1. 프로젝트 초기 파일 (US-07)
- `requirements.txt` — `flask` 포함
- `app.py` — Flask 초기화, DB 자동 생성(`users.db`), `results/` 자동 생성, 홍길동/1111 pre-insert
- `quiz.csv` 확인 — 컬럼: `Question,Example_A,Example_B,Example_C,Example_D,Answer,Explanation`
- `templates/login.html`, `templates/quiz.html`, `templates/result.html`
- `static/style.css` — **DESIGN.md 토큰만 사용** (임의 색상 코드 직접 입력 금지)

### 2-2. 라우트 구현
```
GET  /        → login.html
POST /login   → 인증 처리 → 성공: /quiz redirect / 실패: 오류 메시지 + login.html
GET  /quiz    → 세션 확인(없으면 / redirect), 새 퀴즈 세션 시작 + 1번 문제 표시
POST /quiz    → 응답 저장, 다음 문제 표시 또는 /result redirect
GET  /result  → 세션 확인(없으면 / redirect), 결과 표시 + results/{이름}.json append 저장
GET  /logout  → 세션 초기화 후 / redirect
```

### 2-3. 핵심 로직
- 문제 추출: `random.sample(questions, 5)` — 세션 내 중복 없음
- 세션 키: `session['username']`, `session['quiz_questions']`, `session['quiz_answers']`, `session['quiz_index']`
- 결과 append: JSON 읽기(없으면 `[]`) → append → 쓰기
- 접근 차단: `session.get('username')` 없으면 `redirect('/')`

### 2-4. DESIGN.md 토큰 적용 규칙 (RULES [GATES] 준수)
| 요소 | 토큰 값 |
|---|---|
| 페이지 배경 | `#F4F4F4` |
| 카드 배경 | `#ffffff` + shadow `0px 4px 12px rgba(0,0,0,0.05)` |
| Primary 버튼 | `#334195` bg / `#ffffff` text / `4px` radius |
| 보기 칩 선택 | `2px solid #334195` + `#dce3f7` bg |
| 정답 | `#2D8A5B` |
| 오답 | `#C23934` |
| 헤딩 폰트 | `Public Sans` 700 |
| 본문 폰트 | `Inter` 400 |
| 진행 바 트랙 | `#E6EBF1` |

---

## Phase 3 — 자체 체크리스트 점검

### US 구현 체크
- [ ] US-01: 로그인 성공/실패/빈칸 처리
- [ ] US-02: 5문제 랜덤, 중복 없음, 진행 표시
- [ ] US-03: 보기 미선택 차단, 다음 문제 이동
- [ ] US-04: 결과 저장(append), 결과보기 페이지
- [ ] US-05: 재도전 시 새 세션 + 새 문제 세트
- [ ] US-06: 비로그인 /quiz, /result 차단
- [ ] US-07: DB 자동 생성, results/ 자동 생성, 계정 pre-insert

### RULES 위반 체크
- [ ] `results/*.json` overwrite 없음 (append만)
- [ ] 외부 API 호출 없음
- [ ] ORM 없음 (`sqlite3` 직접)
- [ ] **임의 색상 코드 없음 — CSS 변수 `var(--color-*)` 또는 DESIGN.md 토큰 값만 사용**

### DESIGN 토큰 게이트 체크
- [ ] 배경 `#F4F4F4` 사용 (임의 회색 코드 없음)
- [ ] 버튼 배경 `#334195` (임의 파랑 없음)
- [ ] 정답 `#2D8A5B` / 오답 `#C23934` (임의 초록/빨강 없음)
- [ ] 폰트 `Public Sans` + `Inter` Google Fonts CDN 로드 확인

### 앱 실행 확인
```powershell
.venv\Scripts\python app.py
```
`http://127.0.0.1:5000` 접속 → 로그인 페이지 노출 확인

미통과 항목 수정 → 재점검 → 전체 통과 후 Phase 4 진입

---

## Phase 4 — QA 자동 실행

11. 앱 실행 중인지 확인 (미실행 시 별도 터미널 요청)

12. AC 기준 테스트 파일 생성 (`.agent\skills\ac-to-test\SKILL.md` 참조):
    - `tests\test_us01.py` — 로그인 AC (AC-01.1~01.4, 01.D)
    - `tests\test_us02_04.py` — 퀴즈 흐름 통합 AC
    - `tests\test_us06.py` — 접근 차단 AC

13. 테스트 실행:
    ```powershell
    .venv\Scripts\python -m pytest tests\ -v --tb=short --tracing=retain-on-failure --screenshot=only-on-failure
    ```

14. 실패 시 수정 후 재실행 (통과할 때까지 반복)

15. 브라우저 디버그 (필요 시):
    ```powershell
    $env:PWDEBUG="1"; .venv\Scripts\python -m pytest -s tests\test_us01.py
    ```

16. 전체 통과 후 `docs\BACKLOG.md` AC → `[x]`, US → 🟢 완료 표시

17. 최종 보고:

| 항목 | 결과 |
|---|---|
| 실행 명령 | `.venv\Scripts\python app.py` |
| 전체 AC | XX / XX 통과 |
| DESIGN 토큰 게이트 | ✅/❌ |
| 실패 AC | 없음 or 목록 |
| 남은 리스크 | 없음 or 내용 |
