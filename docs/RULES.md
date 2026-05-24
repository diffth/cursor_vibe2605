# RULES
> 입력: PRD.md + DESIGN.md (Intellect Professional)
> 생성 기준: 지침_개발.md v9.0.1

## 에이전트 행동 규칙 (고정, 모든 프로젝트 공통)
- 모호한 요구사항은 추정하지 않고 질문한다
- 변경 후 검증 결과를 기록으로 남긴다
- 명시된 기능 외 임의 확장하지 않는다

---

## 프로젝트 규칙 (개별)

### 금지 [PROHIBITIONS]
- 외부 API 호출 금지 (모든 기능은 로컬 Flask + SQLite3 + CSV로만 구현)
- `results/{이름}.json` 파일 덮어쓰기(overwrite) 금지 — 반드시 기존 배열에 append
- 임의 회원가입 기능 추가 금지 (DB 계정은 관리자 사전 입력 전용)
- 이전 문제 되돌아가기 기능 추가 금지 (단방향 순차 진행)
- `quiz.csv` 컬럼 구조(Question, Example_A~D, Answer, Explanation) 임의 변경 금지
- `activate.bat` / `source .venv/bin/activate` 사용 금지 — `.venv\Scripts\python` 직접 경로만

### 코드 규칙 [CODE_RULES]
- Flask session으로만 퀴즈 상태(출제 문제 목록·응답 목록·현재 인덱스) 관리
- `templates/` 하위에 화면별 HTML 파일 1개씩 분리 (`login.html` / `quiz.html` / `result.html`)
- ORM 사용 금지 — `sqlite3` 표준 모듈 직접 사용
- 비밀번호 평문 저장 허용 (로컬 전용 서비스)
- 모든 Python 실행은 `.venv\Scripts\python` 직접 경로 사용
- CSS·JS는 `static/style.css` 단일 파일에 관리; 인라인 스타일은 레이아웃 보조에만 허용

### 검증 게이트 [GATES]
- 모든 BACKLOG AC가 통과되어야 머지 가능
- 로그인 없이 `/quiz` 또는 `/result` 접근 시 URL이 `/`로 리다이렉트되어야 한다
- `results/{이름}.json`이 매 완료 시 append(기존 기록 보존)되어야 한다
- 동일 세션 5문제 내 중복 문제가 없어야 한다
- **코드의 색상·폰트·간격은 DESIGN.md(Intellect Professional)의 토큰만 사용한다 (임의 색상 코드 직접 사용 금지)**

### 외부 의존성 [DEPENDENCIES]
- OS: Windows (PowerShell / CMD)
- 실행 환경: 로컬 전용 `http://127.0.0.1:5000`
- DB: SQLite3 파일 (`users.db`) — 회원 테이블만 존재
- 문제 파일: `quiz.csv` (프로젝트 루트, 134문제 이상 수록)
- 결과 저장: `results/` 폴더 (서버 기동 시 자동 생성)
- 폰트: Google Fonts CDN — `Public Sans` (헤딩), `Inter` (본문)
- Python 패키지: `flask` (`requirements.txt` 관리)
- QA 패키지: `pytest`, `pytest-playwright`, `python-dotenv`

---

## DESIGN.md 토큰 참조 (Intellect Professional)

| 토큰 | 값 | 용도 |
|---|---|---|
| `--color-bg` | `#F4F4F4` | 페이지 배경 |
| `--color-surface` | `#ffffff` | 카드 배경 |
| `--color-primary` | `#334195` | 버튼·강조 |
| `--color-primary-dark` | `#19287d` | 상단바·hover |
| `--color-success` | `#2D8A5B` | 정답 |
| `--color-error` | `#C23934` | 오답·오류 |
| `--color-text` | `#1b1c1c` | 본문 텍스트 |
| `--color-text-muted` | `#454651` | 부가 텍스트 |
| `--color-outline-var` | `#c6c5d3` | 보기 칩 기본 테두리 |
| `--color-selected-chip` | `#dce3f7` | 선택된 보기 배경 |
| `--radius-btn` | `4px` | 버튼·인풋 |
| `--radius-card` | `8px` | 카드 |
| `--shadow-card` | `0px 4px 12px rgba(0,0,0,0.05)` | 카드 그림자 |
| `Public Sans` | 700/600 | 헤딩 |
| `Inter` | 400/600 | 본문·레이블 |
