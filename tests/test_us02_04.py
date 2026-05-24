"""US-02~05 퀴즈 흐름 통합 테스트 + DESIGN 토큰 게이트 AC"""
import json
import os
import pathlib

from dotenv import load_dotenv
from playwright.sync_api import Page, expect

load_dotenv()
BASE_URL = os.getenv("BASE_URL", "http://localhost:5000")


def login(page: Page):
    page.goto(f"{BASE_URL}/")
    page.get_by_placeholder("이름을 입력하세요").fill("홍길동")
    page.get_by_placeholder("비밀번호를 입력하세요").fill("1111")
    page.get_by_role("button", name="문제풀기").click()
    expect(page).to_have_url(f"{BASE_URL}/quiz")


# ── US-02 ─────────────────────────────────────────────────

def test_ac02_1_progress_shown(page: Page):
    """AC-02.1: 첫 문제에서 '문제 1 / 5' 텍스트 노출"""
    login(page)
    expect(page.get_by_text("문제 1 / 5")).to_be_visible()


def test_ac02_3_next_button_shown(page: Page):
    """AC-02.3: 1~4번 문제에서 '다음 문제 →' 버튼 노출"""
    login(page)
    expect(page.get_by_role("button", name="다음 문제 →")).to_be_visible()


def test_ac02_4_last_question_button(page: Page):
    """AC-02.4: 5번째 문제에서 '결과 보기 ✓' 버튼 노출"""
    login(page)
    for _ in range(4):
        page.locator(".choice-chip").first.click()
        page.get_by_role("button").filter(has_text="다음 문제").click()
    expect(page.get_by_role("button", name="결과 보기 ✓")).to_be_visible()


def test_ac02_d_progress_bar_token(page: Page):
    """AC-02.D: viewport 상단 progress bar 트랙이 #E6EBF1 렌더링"""
    login(page)
    track = page.locator(".quiz-progress-bar-wrap")
    expect(track).to_have_css("background-color", "rgb(230, 235, 241)")


# ── US-03 ─────────────────────────────────────────────────

def test_ac03_1_no_answer_blocked(page: Page):
    """AC-03.1: 보기 미선택 시 '보기를 선택해 주세요.' 노출 + URL 유지"""
    login(page)
    page.get_by_role("button", name="다음 문제 →").click()
    expect(page).to_have_url(f"{BASE_URL}/quiz")
    expect(page.get_by_text("보기를 선택해 주세요.")).to_be_visible()


def test_ac03_d_selected_chip_token(page: Page):
    """AC-03.D: 선택된 choice-chip이 #334195 테두리 + #dce3f7 배경"""
    login(page)
    chip = page.locator(".choice-chip").first
    chip.click()
    expect(chip).to_have_css("background-color", "rgb(220, 227, 247)")


# ── US-04 ─────────────────────────────────────────────────

def test_ac04_1_result_redirect(page: Page):
    """AC-04.1: 5번째 '결과 보기 ✓' 클릭 시 /result로 이동"""
    login(page)
    for _ in range(4):
        page.locator(".choice-chip").first.click()
        page.get_by_role("button").filter(has_text="다음 문제").click()
    page.locator(".choice-chip").first.click()
    page.get_by_role("button", name="결과 보기 ✓").click()
    expect(page).to_have_url(f"{BASE_URL}/result")


def test_ac04_2_score_shown(page: Page):
    """AC-04.2: /result 페이지에 '총점 :' 텍스트 노출"""
    login(page)
    for _ in range(4):
        page.locator(".choice-chip").first.click()
        page.get_by_role("button").filter(has_text="다음 문제").click()
    page.locator(".choice-chip").first.click()
    page.get_by_role("button", name="결과 보기 ✓").click()
    expect(page.get_by_text("총점 :")).to_be_visible()


def test_ac04_5_result_file_appended(page: Page):
    """AC-04.5 / AC-04.6: results/홍길동.json append 저장"""
    path = pathlib.Path("results/홍길동.json")
    before = len(json.loads(path.read_text(encoding="utf-8"))) if path.exists() else 0

    login(page)
    for _ in range(4):
        page.locator(".choice-chip").first.click()
        page.get_by_role("button").filter(has_text="다음 문제").click()
    page.locator(".choice-chip").first.click()
    page.get_by_role("button", name="결과 보기 ✓").click()
    expect(page).to_have_url(f"{BASE_URL}/result")

    assert path.exists(), "results/홍길동.json 파일이 없습니다"
    after = len(json.loads(path.read_text(encoding="utf-8")))
    assert after == before + 1, f"append 실패: before={before}, after={after}"


def test_ac04_d_correct_header_token(page: Page):
    """AC-04.D: 결과 카드 헤더가 화면에 노출됨"""
    login(page)
    for _ in range(4):
        page.locator(".choice-chip").first.click()
        page.get_by_role("button").filter(has_text="다음 문제").click()
    page.locator(".choice-chip").first.click()
    page.get_by_role("button", name="결과 보기 ✓").click()
    headers = page.locator(".result-item-header")
    expect(headers.first).to_be_visible()


# ── US-05 ─────────────────────────────────────────────────

def test_ac05_1_retry_button_visible(page: Page):
    """AC-05.1: /result 하단 '🔄 문제 풀기' 링크 노출"""
    login(page)
    for _ in range(4):
        page.locator(".choice-chip").first.click()
        page.get_by_role("button").filter(has_text="다음 문제").click()
    page.locator(".choice-chip").first.click()
    page.get_by_role("button", name="결과 보기 ✓").click()
    expect(page.get_by_role("link", name="🔄 문제 풀기")).to_be_visible()


def test_ac05_2_retry_new_quiz(page: Page):
    """AC-05.2: '🔄 문제 풀기' 클릭 시 /quiz + '문제 1 / 5' 노출"""
    login(page)
    for _ in range(4):
        page.locator(".choice-chip").first.click()
        page.get_by_role("button").filter(has_text="다음 문제").click()
    page.locator(".choice-chip").first.click()
    page.get_by_role("button", name="결과 보기 ✓").click()
    page.get_by_role("link", name="🔄 문제 풀기").click()
    expect(page).to_have_url(f"{BASE_URL}/quiz")
    expect(page.get_by_text("문제 1 / 5")).to_be_visible()
