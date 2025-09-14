
from flask import Flask, render_template, request, redirect, url_for, session, flash
import sqlite3
import pandas as pd
import random

app = Flask(__name__)
app.secret_key = 'supersecretkey'

# Database initialization
def init_db():
    conn = sqlite3.connect('users.db')
    c = conn.cursor()
    c.execute('''
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT NOT NULL UNIQUE,
            password TEXT NOT NULL
        )
    ''')
    c.execute('INSERT OR IGNORE INTO users (username, password) VALUES (?, ?)', ('홍길동', '1111'))
    conn.commit()
    conn.close()

def get_db_connection():
    conn = sqlite3.connect('users.db')
    conn.row_factory = sqlite3.Row
    return conn


# Quiz data loading
def load_quiz_data():
    try:
        df = pd.read_csv('quiz.csv')
        return df.to_dict(orient='records')
    except FileNotFoundError:
        print("Error: quiz.xlsx not found. Please create the quiz file.")
        return []

quiz_data = load_quiz_data()


# Routes
@app.route('/')
def index():
    return redirect(url_for('login'))

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        conn = get_db_connection()
        user = conn.execute('SELECT * FROM users WHERE username = ? AND password = ?', (username, password)).fetchone()
        conn.close()
        if user:
            session['logged_in'] = True
            session['username'] = user['username']
            flash('로그인 성공!', 'success')
            return redirect(url_for('quiz'))
        else:
            flash('아이디 또는 비밀번호가 틀렸습니다.', 'danger')
    return render_template('login.html')

@app.route('/logout')
def logout():
    session.pop('logged_in', None)
    session.pop('username', None)
    flash('로그아웃 되었습니다.', 'info')
    return redirect(url_for('login'))

@app.route('/quiz', methods=['GET', 'POST'])
def quiz():
    if not session.get('logged_in'):
        return redirect(url_for('login'))

    if 'questions' not in session or request.args.get('new'):
        selected_questions = random.sample(quiz_data, 5) if len(quiz_data) >= 5 else quiz_data
        session['questions'] = selected_questions
        session['current_question_idx'] = 0
        session['answers'] = [None] * len(selected_questions)
        session['score'] = 0

    current_question_idx = session.get('current_question_idx')
    questions = session.get('questions')

    if request.method == 'POST':
        user_answer = request.form.get('answer')
        if user_answer is not None:
            session['answers'][current_question_idx] = user_answer

        if current_question_idx < len(questions) - 1:
            session['current_question_idx'] += 1
        else:
            return redirect(url_for('results'))

    current_question_idx = session.get('current_question_idx')
    questions = session.get('questions')

    if not questions:
        flash('문제를 불러올 수 없습니다. quiz.xlsx 파일을 확인해주세요.', 'danger')
        return redirect(url_for('index'))

    question = questions[current_question_idx]
    return render_template('quiz.html', question=question, question_num=current_question_idx + 1, total_questions=len(questions))


@app.route('/results')
def results():
    if not session.get('logged_in'):
        return redirect(url_for('login'))

    questions = session.get('questions', [])
    answers = session.get('answers', [])
    score = 0
    results_detail = []

    for i, q in enumerate(questions):
        correct = str(q['정답']).strip().lower()
        user_ans = str(answers[i]).strip().lower() if answers[i] is not None else ''
        is_correct = (correct == user_ans)
        if is_correct:
            score += 1
        results_detail.append({
            'question_num': i + 1,
            'question_content': q['문제'],
            'correct_answer': q['정답'],
            'user_answer': answers[i] if answers[i] is not None else '미응답',
            'explanation': q.get('해설', '해설이 없습니다.'),
            'is_correct': is_correct
        })

    session['score'] = score

    # Generate JSON results for storage (as per diagram)
    # In a real application, you would save this to a database
    import datetime
    result_json = {
        'student_name': session.get('username', 'Unknown'),
        'date': datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
        'total_score': score,
        'details': [{
            'question': rd['question_content'],
            'correct_answer': rd['correct_answer'],
            'student_answer': rd['user_answer'],
            'explanation': rd['explanation'],
            'is_correct': rd['is_correct']
        } for rd in results_detail]
    }
    print("Quiz Result JSON:", result_json) # For demonstration, print to console

    return render_template('results.html', score=score, total_questions=len(questions), results_detail=results_detail)


if __name__ == '__main__':
    init_db()
    app.run(debug=True)
