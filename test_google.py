# 정규식 처리를 위한 regex 패키지 불러오기
import re
# playwright의 expect 함수 불러오기
from playwright.sync_api import expect

def test_google_search(page):
    """
    구글 메인 페이지에서 'Playwright 파이썬'을 검색하고
    결과 페이지의 타이틀에 'Playwright'가 포함되어 있는지 검증하는 테스트입니다.
    """
    # 1. 구글 메인 페이지로 이동
    page.goto("https://www.google.com/")
    
    # [참고] 쿠키 동의 팝업 처리 로직 (필요시 주석처리)
    try:
        page.get_by_role("button", name="Accept all").click(timeout=3000)
    except:
        print("No popup")
    
    # 2. '검색'이라는 이름을 가진 입력창(combobox)을 찾아 검색어 입력
    page.get_by_role("combobox", name="검색").fill("Playwright 파이썬")
    
    # 3. 엔터키를 입력하여 검색 실행
    page.keyboard.press("Enter")
    
    # 4. 페이지 타이틀에 'Playwright' 문자열이 포함되어 있는지 검증 (대소문자 무시)
    expect(page).to_have_title(re.compile("Playwright", re.IGNORECASE))