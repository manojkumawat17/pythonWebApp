import os
from datetime import datetime

from flask import Flask, render_template, request

app = Flask(__name__)


@app.route("/", methods=["GET", "POST"])
def home():
    display_name = ""
    work_type = ""
    salary = ""
    submitted_date = ""
    math_status = ""
    math_feedback = ""
    math_result = ""
    selected_operation = "add"

    if request.method == "POST":
        display_name = request.form.get("name", "").strip()
        work_type = request.form.get("work_type", "").strip()
        salary = request.form.get("salary", "").strip()

        if not display_name:
            display_name = "friend"
        if not work_type:
            work_type = "Not provided"
        if not salary:
            salary = "Not provided"

        submitted_date = datetime.now().strftime("%d %B %Y")

        selected_operation = request.form.get("operation", "add")
        number1_text = request.form.get("number1", "").strip()
        number2_text = request.form.get("number2", "").strip()
        user_answer_text = request.form.get("user_answer", "").strip()

        if number1_text and number2_text and user_answer_text:
            try:
                number1 = float(number1_text)
                number2 = float(number2_text)
                user_answer = float(user_answer_text)

                if selected_operation == "subtract":
                    correct_answer = number1 - number2
                    math_result = f"{number1} - {number2} = {correct_answer}"
                elif selected_operation == "multiply":
                    correct_answer = number1 * number2
                    math_result = f"{number1} × {number2} = {correct_answer}"
                elif selected_operation == "divide":
                    if number2 == 0:
                        math_status = "Fail"
                        math_feedback = "Division by zero is not allowed."
                        math_result = ""
                    else:
                        correct_answer = number1 / number2
                        math_result = f"{number1} ÷ {number2} = {correct_answer}"
                else:
                    correct_answer = number1 + number2
                    math_result = f"{number1} + {number2} = {correct_answer}"

                if math_status != "Fail" or not math_feedback:
                    if abs(user_answer - correct_answer) < 1e-9:
                        math_status = "Pass"
                        math_feedback = "Correct answer!"
                    else:
                        math_status = "Fail"
                        math_feedback = f"Not quite. The correct answer is {correct_answer}."
            except ValueError:
                math_status = "Fail"
                math_feedback = "Please enter valid numbers."

    return render_template(
        "index.html",
        display_name=display_name,
        work_type=work_type,
        salary=salary,
        submitted_date=submitted_date,
        math_status=math_status,
        math_feedback=math_feedback,
        math_result=math_result,
        selected_operation=selected_operation,
    )


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    print(f"Starting server on port {port}...,,......")
    app.run(debug=True, host="0.0.0.0", port=port)
