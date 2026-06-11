from flask import Flask, render_template, request

app = Flask(__name__)

answers = {
    "q1": "B",
    "q2": "C",
    "q3": "B",
    "q4": "C",
    "q5": "C"
}

@app.route("/")
def login():
    return render_template("login.html")

@app.route("/quiz", methods=["POST"])
def quiz():
    name = request.form["name"]
    return render_template("quiz.html", name=name)

@app.route("/result", methods=["POST"])
def result():

    score = 0

    for q, ans in answers.items():
        if request.form.get(q) == ans:
            score += 4

    name = request.form.get("name")

    return render_template(
        "result.html",
        name=name,
        score=score
    )

if __name__ == "__main__":
    app.run(debug=True)