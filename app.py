from flask import Flask, render_template, request, session, redirect, url_for
import datetime

app = Flask(__name__)
app.secret_key = "thinkchamp-quiz-secret"

QUESTIONS = [
    {"id": 1, "question": "What is Python?", "options": ["A type of snake only", "A high-level programming language", "A database engine", "A web browser"], "answer": 1, "explanation": "Python is a high-level, interpreted programming language known for its readability."},
    {"id": 2, "question": "What does AI stand for?", "options": ["Automated Input", "Advanced Internet", "Artificial Intelligence", "Applied Iteration"], "answer": 2, "explanation": "AI stands for Artificial Intelligence."},
    {"id": 3, "question": "Which of these is a Python data structure?", "options": ["Dictionary", "Folder", "Pointer", "Schema"], "answer": 0, "explanation": "Dictionaries store key-value pairs."},
    {"id": 4, "question": "What is Machine Learning a subset of?", "options": ["Web Development", "Artificial Intelligence", "Cybersecurity", "Hardware Design"], "answer": 1, "explanation": "ML is a subset of AI."},
    {"id": 5, "question": "Which symbol starts a comment in Python?", "options": ["//", "/*", "#", "--"], "answer": 2, "explanation": "Python comments start with #."},
    {"id": 6, "question": "Which library is popular for deep learning in Python?", "options": ["NumPy", "TensorFlow", "Flask", "Requests"], "answer": 1, "explanation": "TensorFlow is a deep learning framework."},
    {"id": 7, "question": "What does NLP stand for in AI?", "options": ["Neural Loop Process", "Natural Language Processing", "Networked Logic Protocol", "Numeric Linear Programming"], "answer": 1, "explanation": "NLP = Natural Language Processing."},
    {"id": 8, "question": "Which Python keyword is used to define a function?", "options": ["func", "def", "function", "define"], "answer": 1, "explanation": "Functions are defined using 'def'."},
    {"id": 9, "question": "What is a neural network inspired by?", "options": ["The solar system", "The human brain", "Road networks", "Tree roots"], "answer": 1, "explanation": "Inspired by neurons in the human brain."},
    {"id": 10, "question": "Which Python function converts a string to an integer?", "options": ["str()", "float()", "int()", "char()"], "answer": 2, "explanation": "int() converts to integer."},
    {"id": 11, "question": "What is supervised learning?", "options": ["Learning without any data", "Learning with labeled data", "Learning without labels", "Learning from random noise"], "answer": 1, "explanation": "Uses labeled input-output pairs."},
    {"id": 12, "question": "Which operator is used for exponentiation in Python?", "options": ["^", "**", "//", "%%"], "answer": 1, "explanation": "Python uses ** for exponentiation."},
    {"id": 13, "question": "Which data type is used to store True or False in Python?", "options": ["String", "Boolean", "Integer", "Float"], "answer": 1, "explanation": "Boolean stores True/False."},
    {"id": 14, "question": "What is the output of print(2 + 3 * 4) in Python?", "options": ["20", "14", "24", "11"], "answer": 1, "explanation": "3*4=12, +2 = 14."},
    {"id": 15, "question": "Which library is commonly used for data manipulation in Python?", "options": ["Django", "Pandas", "Flask", "BeautifulSoup"], "answer": 1, "explanation": "Pandas is for data manipulation."},
    {"id": 16, "question": "What is a chatbot?", "options": ["A hardware device", "A program that simulates conversation", "A Python compiler", "A robot arm"], "answer": 1, "explanation": "AI program that simulates conversation."},
    {"id": 17, "question": "Which loop keyword exits the loop immediately in Python?", "options": ["next", "exit", "break", "stop"], "answer": 2, "explanation": "'break' exits the loop."},
    {"id": 18, "question": "Which of these is a type of machine learning?", "options": ["Supervised Learning", "Unsupervised Learning", "Reinforcement Learning", "All of the above"], "answer": 3, "explanation": "All three are major ML types."},
    {"id": 19, "question": "Which Python built-in function returns the length of a list?", "options": ["count()", "size()", "length()", "len()"], "answer": 3, "explanation": "len() returns length."},
    {"id": 20, "question": "What does OCR stand for?", "options": ["Optical Character Recognition", "Online Chat Response", "Operating Computer Routine", "Object Classification Rule"], "answer": 0, "explanation": "OCR = Optical Character Recognition."},
]

QUESTION_TIME = 20


@app.route("/")
def index():
    return render_template("index.html", total=len(QUESTIONS))


@app.route("/start")
def start():
    session["index"] = 0
    session["score"] = 0
    session["answers"] = []
    return redirect(url_for("question"))


@app.route("/question", methods=["GET", "POST"])
def question():
    idx = session.get("index", 0)
    if request.method == "POST":
        try:
            chosen = int(request.form.get("choice", -1))
        except ValueError:
            chosen = -1

        q = QUESTIONS[idx]
        correct = chosen == q["answer"]
        if correct:
            session["score"] = session.get("score", 0) + 1

        ans = session.get("answers", [])
        ans.append({
            "id": q["id"],
            "question": q["question"],
            "chosen": chosen,
            "correct_index": q["answer"],
            "correct": correct,
            "explanation": q["explanation"],
        })
        session["answers"] = ans
        session["index"] = idx + 1

        if session["index"] >= len(QUESTIONS):
            return redirect(url_for("result"))
        return redirect(url_for("question"))

    if idx >= len(QUESTIONS):
        return redirect(url_for("result"))

    q = QUESTIONS[idx]
    return render_template(
        "question.html",
        q=q,
        idx=idx,
        total=len(QUESTIONS),
        time_limit=QUESTION_TIME,
    )


@app.route("/result")
def result():
    score = session.get("score", 0)
    total = len(QUESTIONS)
    answers = session.get("answers", [])

    try:
        with open("scores.txt", "a", encoding="utf-8") as f:
            f.write(f"{datetime.datetime.now().isoformat(timespec='seconds')} - Score: {score}/{total}\n")
    except Exception:
        pass

    return render_template("result.html", score=score, total=total, answers=answers, questions=QUESTIONS)


@app.route("/restart")
def restart():
    session.clear()
    return redirect(url_for("index"))


if __name__ == "__main__":
    app.run(debug=True)
