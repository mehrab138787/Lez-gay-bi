from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/submit", methods=["POST"])
def submit():
    data = request.json
    answers = data.get("answers", [])
    gender = data.get("gender", "male")  # اضافه می‌کنیم جنسیت

    gay = sum(1 for a in answers if a == 1)
    lesbian = sum(1 for a in answers if a == 2)
    bisexual = sum(1 for a in answers if a == 3)
    total = len(answers) or 1

    # اعمال منطق جنسیت
    if gender == "male":
        lesbian = 0
        total_effective = gay + bisexual or 1
        result = {
            "gay": round(gay / total_effective * 100),
            "lesbian": 0,
            "bisexual": round(bisexual / total_effective * 100)
        }
    else:  # دختر
        gay = 0
        total_effective = lesbian + bisexual or 1
        result = {
            "gay": 0,
            "lesbian": round(lesbian / total_effective * 100),
            "bisexual": round(bisexual / total_effective * 100)
        }

    return jsonify(result)

if __name__ == "__main__":
    app.run(debug=True)
