# app.py
from flask import Flask, render_template, request, redirect, url_for
from src.expense_manager import ExpenseManager

app = Flask(__name__)
manager = ExpenseManager()

# -------------------- HOME --------------------
@app.route("/")
def home():
    return render_template("index.html")

# -------------------- ADD EXPENSE --------------------
@app.route("/add", methods=["GET", "POST"])
def add_expense():
    if request.method == "POST":
        category = request.form["category"]
        amount = float(request.form["amount"])
        description = request.form["description"]
        manager.add_expense(category, amount, description)
        return redirect(url_for("view_expenses"))

    return render_template("add_expense.html")

# -------------------- VIEW EXPENSES --------------------
@app.route("/view")
def view_expenses():
    expenses = manager.get_expenses()
    return render_template("view_expenses.html", expenses=expenses)

# -------------------- DELETE EXPENSE --------------------
@app.route("/delete/<int:exp_id>")
def delete_expense(exp_id):
    manager.delete_expense(exp_id)
    return redirect(url_for("view_expenses"))

# -------------------- TEXT REPORT --------------------
@app.route("/report", methods=["GET", "POST"])
def report():
    report_text = None
    if request.method == "POST":
        month = int(request.form["month"])
        year = int(request.form["year"])
        report_text = manager.monthly_report_web(month, year)
    return render_template("report.html", report=report_text)

# -------------------- GRAPHICAL REPORT --------------------
@app.route("/graph-report", methods=["GET", "POST"])
def graph_report():
    chart_url = None
    if request.method == "POST":
        month = int(request.form["month"])
        year = int(request.form["year"])
        chart_url = manager.monthly_report_chart(month, year)
    return render_template("graph_report.html", chart_url=chart_url)

if __name__ == "__main__":
    app.run(debug=True)
