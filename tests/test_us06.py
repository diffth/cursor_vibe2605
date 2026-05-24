"""US-06 비로그인 접근 차단 테스트"""
import os
from dotenv import load_dotenv
from playwright.sync_api import Page, expect

load_dotenv()
BASE_URL = os.getenv("BASE_URL", "http://localhost:5000")


def test_ac06_1_block_quiz_without_login(page: Page):
    """AC-06.1: 비로그인 /quiz 접근 시 /로 리다이렉트"""
    page.goto(f"{BASE_URL}/quiz")
    expect(page).to_have_url(f"{BASE_URL}/")


def test_ac06_2_block_result_without_login(page: Page):
    """AC-06.2: 비로그인 /result 접근 시 /로 리다이렉트"""
    page.goto(f"{BASE_URL}/result")
    expect(page).to_have_url(f"{BASE_URL}/")
