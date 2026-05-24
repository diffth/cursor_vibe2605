import csv
import json
import os
import random
import sqlite3
from datetime import datetime
from pathlib import Path

from flask import (Flask, redirect, render_template, request, session, url_for)

app = Flask(__name__)
app.secret_key = "quiz-secret-key-2026"

DB_PATH = "users.db"
RESULTS_DIR = Path("results")
QUIZ_CSV = "quiz.csv"
QUIZ_COUNT = 5


# ── 초기화 ──────────────────────────────────────────────
def init_db():
    RESULTS_DIR.mkdir(exist_ok=True)
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()
    cur.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id       INTEGER PRIMARY KEY AUTOINCREMENT,
            name     TEXT NOT NULL,
            password TEXT NOT NULL
        )
    """)
    cur.execute("SELECT COUNT(*) FROM users WHERE name = '홍길동'")
    if cur.fetchone()[0] == 0:
        cur.execute("INSERT INTO users (name, password) VALUES (?, ?)", ("홍길동", "1111"))
    conn.commit()
    conn.close()


def load_questions():
    questions = []
    with open(QUIZ_CSV, encoding="utf-8-sig") as f:
        reader = csv.DictReader(f)
        for row in reader:
            questions.append(row)
    return questions


def check_login(name, password):
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()
    cur.execute("SELECT id FROM users WHERE name = ? AND password = ?", (name, password))
    row = cur.fetchone()
    conn.close()
    return row is not None


def save_result(username, result_data):
    path = RESULTS_DIR / f"{username}.json"
    records = []
    if path.exists():
        try:
            records = json.loads(path.read_text(encoding="utf-8"))
        except (json.JSONDecodeError, ValueError):
            records = []
    records.append(result_data)
    path.write_text(json.dumps(records, ensure_ascii=False, indent=2), encoding="utf-8")


# ── 라우트 ──────────────────────────────────────────────
@app.route("/")
def index():
    return render_template("login.html")


@app.route("/login", methods=["POST"])
def login():
    name = request.form.get("name", "").strip()
    password = request.form.get("password", "").strip()

    if not name or not password:
        return render_template("login.html", error="이름과 비밀번호를 모두 입력해 주세요.")

    if not check_login(name, password):
        return render_template("login.html", error="이름 또는 비밀번호가 올바르지 않습니다.")

    session.clear()
    session["username"] = name
    return redirect(url_for("quiz"))


@app.route("/quiz", methods=["GET", "POST"])
def quiz():
    if not session.get("username"):
        return redirect(url_for("index"))

    if request.method == "POST":
        answer = request.form.get("answer", "").strip()
        if not answer:
            idx = session.get("quiz_index", 0)
            questions = session.get("quiz_questions", [])
            total = len(questions)
            q = questions[idx]
            return render_template(
                "quiz.html",
                question=q,
                index=idx,
                total=total,
                error="보기를 선택해 주세요.",
            )

        answers = session.get("quiz_answers", [])
        answers.append(answer)
        session["quiz_answers"] = answers

        idx = session.get("quiz_index", 0) + 1
        session["quiz_index"] = idx

        questions = session.get("quiz_questions", [])
        if idx >= len(questions):
            return redirect(url_for("result"))

        q = questions[idx]
        total = len(questions)
        return render_template("quiz.html", question=q, index=idx, total=total)

    # GET: 새 퀴즈 세션 시작
    all_questions = load_questions()
    count = min(QUIZ_COUNT, len(all_questions))
    selected = random.sample(all_questions, count)
    session["quiz_questions"] = selected
    session["quiz_answers"] = []
    session["quiz_index"] = 0

    return render_template("quiz.html", question=selected[0], index=0, total=count)


@app.route("/result")
def result():
    if not session.get("username"):
        return redirect(url_for("index"))

    questions = session.get("quiz_questions", [])
    answers = session.get("quiz_answers", [])

    if not questions or len(answers) < len(questions):
        return redirect(url_for("quiz"))

    results_list = []
    score = 0
    for i, q in enumerate(questions):
        my_ans = answers[i] if i < len(answers) else ""
        correct = q["Answer"].strip()

        # 정답 비교: "a. ~" 형식에서 앞 글자(a/b/c/d)만 추출해 비교
        def extract_letter(s):
            s = s.strip().lower()
            if s and s[0] in "abcd":
                return s[0]
            return s

        is_correct = extract_letter(my_ans) == extract_letter(correct)
        if is_correct:
            score += 1

        results_list.append({
            "question": q["Question"],
            "example_a": q["Example_A"],
            "example_b": q["Example_B"],
            "example_c": q["Example_C"],
            "example_d": q["Example_D"],
            "my_answer": my_ans,
            "correct_answer": correct,
            "is_correct": is_correct,
            "explanation": q["Explanation"],
        })

    # results/{이름}.json에 append 저장
    record = {
        "date": datetime.now().strftime("%Y-%m-%dT%H:%M:%S"),
        "score": score,
        "total": len(questions),
        "questions": [
            {
                "question": r["question"],
                "my_answer": r["my_answer"],
                "correct_answer": r["correct_answer"],
                "is_correct": r["is_correct"],
                "explanation": r["explanation"],
            }
            for r in results_list
        ],
    }
    save_result(session["username"], record)

    username = session["username"]
    return render_template(
        "result.html",
        results=results_list,
        score=score,
        total=len(questions),
        username=username,
    )


@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("index"))


# ── 실행 ──────────────────────────────────────────────
if __name__ == "__main__":
    init_db()
    app.run(debug=True)
