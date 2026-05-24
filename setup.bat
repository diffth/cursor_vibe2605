@echo off
chcp 65001 > nul

if exist .venv (
    echo [INFO] 기존 .venv 사용
    goto install_step
)

echo [1/4] 가상환경 생성 중...
python -m venv .venv
if errorlevel 1 (
    echo [ERROR] 가상환경 생성 실패. Python 3.x가 설치되어 있는지 확인하세요.
    pause
    exit /b 1
)

:install_step
echo [2/4] pip 업그레이드 중...
.venv\Scripts\python -m pip install --upgrade pip
if errorlevel 1 (echo [ERROR] pip 업그레이드 실패. & pause & exit /b 1)

echo [3/4] 패키지 설치 중...
.venv\Scripts\python -m pip install -r requirements.txt
if errorlevel 1 (echo [ERROR] 패키지 설치 실패. & pause & exit /b 1)

echo [4/4] QA 패키지 및 Playwright 설치 중...
.venv\Scripts\python -m pip install pytest pytest-playwright python-dotenv
.venv\Scripts\python -m playwright install chromium
if errorlevel 1 (echo [ERROR] Playwright 설치 실패. & pause & exit /b 1)

echo.
echo ========================================
echo  세팅 완료!
echo ========================================
echo   앱 실행   : .venv\Scripts\python app.py
echo   테스트    : .venv\Scripts\python -m pytest tests\ -v
echo   브라우저  : http://127.0.0.1:5000
echo ========================================
pause
