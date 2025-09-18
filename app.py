from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/submit", methods=["POST"])
def submit():
    data = request.json or {}
    answers = data.get("answers", [])
    gender = data.get("gender")  # expecting 'male' or 'female'

    # شمارش بر اساس mapping: 
    # 1 => same-sex (همجنس), 2 => opposite-sex (جنس مخالف), 3 => both (دوجنس‌گرا)
    same = sum(1 for a in answers if a == 1)
    opp = sum(1 for a in answers if a == 2)
    both = sum(1 for a in answers if a == 3)

    # طبق خواسته تو: همیشه سه گزینه نمایش داده میشه اما در محاسبه
    # برای مرد: لزبین = 0، برای زن: گی = 0
    if gender == "male":
        gay = same
        lesbian = 0
        bisexual = both
        effective_total = gay + bisexual
    elif gender == "female":
        lesbian = same
        gay = 0
        bisexual = both
        effective_total = lesbian + bisexual
    else:
        # اگر جنسیت تعیین نشده باشه؛ ضریب پیش‌فرض: همه حساب میشن (یا می‌تونید خطا بدید)
        gay = same
        lesbian = 0
        bisexual = both
        effective_total = gay + bisexual

    # اگر effective_total == 0 یعنی پاسخ‌ها فقط "جنس مخالف" بودن (straight)
    # در این حالت برای نشون دادن شفافیت، ما یک فیلد hetero برمی‌گردونیم.
    if effective_total == 0:
        result = {
            "gay": 0,
            "lesbian": 0,
            "bisexual": 0,
            "hetero": 100,
            "note": "پاسخ‌ها نشان می‌دهد بیشتر تمایلات به جنس مخالف است (هتروسکشوال)."
        }
    else:
        result = {
            "gay": round(gay / effective_total * 100),
            "lesbian": round(lesbian / effective_total * 100),
            "bisexual": round(bisexual / effective_total * 100),
            "hetero": 0,
            "note": ""
        }

    return jsonify(result)

if __name__ == "__main__":
    app.run(debug=True)
