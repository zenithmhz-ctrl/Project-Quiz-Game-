from flask import Flask, render_template, request

app = Flask(__name__)


# Function to load questions
def load_questions():

    questions = []

    try:

        with open("questions.txt", "r", encoding="utf-8") as file:

            for line in file:

                parts = line.strip().split("|")

                if len(parts) == 6:

                    question = {
                        "question": parts[0],
                        "options": parts[1:5],
                        "answer": parts[5]
                    }

                    questions.append(question)

    except FileNotFoundError:

        print("ERROR: questions.txt file not found!")

    return questions


# Home page
@app.route("/")
def home():

    questions = load_questions()

    return render_template(
        "index.html",
        questions=questions
    )


# Submit quiz
@app.route("/submit", methods=["POST"])
def submit():

    questions = load_questions()

    score = 0

    try:

        # Check every question
        for i, question in enumerate(questions):

            # Get user's answer
            user_answer = request.form.get(
                f"question{i}"
            )

            # Compare answer
            if user_answer == question["answer"]:

                score += 1

    except Exception as e:

        print("ERROR:", e)

    return render_template(
        "result.html",
        score=score,
        total=len(questions)
    )


# Start application
if __name__ == "__main__":

    app.run(debug=True)