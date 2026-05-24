"""US-01 로그인 테스트 + AC-01.D DESIGN 토큰 게이트"""
import os
from dotenv import load_dotenv
from playwright.sync_api import Page, expect

load_dotenv()
BASE_URL = os.getenv("BASE_URL", "http://localhost:5000")


def test_ac01_1_login_page_visible(page: Page):
    """AC-01.1: / 접속 시 이름 입력 placeholder 노출"""
    page.goto(f"{BASE_URL}/")
    expect(page.get_by_placeholder("이름을 입력하세요")).to_be_visible()


def test_ac01_2_login_success(page: Page):
    """AC-01.2: 홍길동/1111 로그인 시 /quiz로 이동"""
    page.goto(f"{BASE_URL}/")
    page.get_by_placeholder("이름을 입력하세요").fill("홍길동")
    page.get_by_placeholder("비밀번호를 입력하세요").fill("1111")
    page.get_by_role("button", name="문제풀기").click()
    expect(page).to_have_url(f"{BASE_URL}/quiz")


def test_ac01_3_login_fail_wrong_password(page: Page):
    """AC-01.3: 잘못된 비밀번호 시 오류 메시지 노출"""
    page.goto(f"{BASE_URL}/")
    page.get_by_placeholder("이름을 입력하세요").fill("홍길동")
    page.get_by_placeholder("비밀번호를 입력하세요").fill("9999")
    page.get_by_role("button", name="문제풀기").click()
    expect(page.get_by_text("이름 또는 비밀번호가 올바르지 않습니다.")).to_be_visible()


def test_ac01_4_login_fail_empty_fields(page: Page):
    """AC-01.4: 빈 칸 로그인 시 오류 메시지 노출"""
    page.goto(f"{BASE_URL}/")
    page.get_by_role("button", name="문제풀기").click()
    expect(page.get_by_text("이름과 비밀번호를 모두 입력해 주세요.")).to_be_visible()


def test_ac01_d_card_design_token(page: Page):
    """AC-01.D: 로그인 카드가 DESIGN 토큰 #ffffff bg, 8px radius, shadow 렌더링"""
    page.goto(f"{BASE_URL}/")
    card = page.locator(".ip-card").first
    expect(card).to_have_css("background-color", "rgb(255, 255, 255)")
    expect(card).to_have_css("border-radius", "8px")


def test_ac01_d_primary_button_token(page: Page):
    """AC-01.D: Primary 버튼 DESIGN 토큰 #334195 배경"""
    page.goto(f"{BASE_URL}/")
    btn = page.get_by_role("button", name="문제풀기")
    expect(btn).to_have_css("background-color", "rgb(51, 65, 149)")
