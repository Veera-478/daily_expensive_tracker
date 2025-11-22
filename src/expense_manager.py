# src/expense_manager.py
from datetime import datetime
from database.db_config import get_connection
import matplotlib.pyplot as plt
import os

class ExpenseManager:

    # ---------------- Add Expense ----------------
    def add_expense(self, category, amount, description):
        conn = get_connection()
        cursor = conn.cursor()
        query = """
        INSERT INTO expenses (category, amount, description, date)
        VALUES (%s, %s, %s, %s)
        """
        today = datetime.now().strftime("%Y-%m-%d")
        cursor.execute(query, (category, amount, description, today))
        conn.commit()
        cursor.close()
        conn.close()

    # ---------------- Get All Expenses ----------------
    def get_expenses(self):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM expenses ORDER BY date DESC")
        data = cursor.fetchall()
        cursor.close()
        conn.close()
        return data

    # ---------------- Delete Expense ----------------
    def delete_expense(self, expense_id):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("DELETE FROM expenses WHERE id=%s", (expense_id,))
        conn.commit()
        cursor.close()
        conn.close()

    # ---------------- Monthly Report (Text) ----------------
    def monthly_report_web(self, month, year):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute(
            "SELECT SUM(amount) FROM expenses WHERE MONTH(date)=%s AND YEAR(date)=%s",
            (month, year)
        )
        total = cursor.fetchone()[0]
        cursor.close()
        conn.close()
        if total:
            return f"Total Expense for {month}/{year} = ₹{total}"
        else:
            return "No expenses found for this month."

    # ---------------- Monthly Report (Chart) ----------------
    def monthly_report_chart(self, month, year):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute(
            "SELECT category, SUM(amount) FROM expenses WHERE MONTH(date)=%s AND YEAR(date)=%s GROUP BY category",
            (month, year)
        )
        data = cursor.fetchall()
        cursor.close()
        conn.close()

        if not data:
            return None

        categories = [row[0] for row in data]
        amounts = [row[1] for row in data]

        # Save chart to static folder for web
        if not os.path.exists("static"):
            os.mkdir("static")

        chart_path = "static/monthly_chart.png"

        # ---------------- PIE CHART ----------------
        plt.figure(figsize=(7,7))
        plt.pie(amounts, labels=categories, autopct='%1.1f%%', startangle=140)
        plt.title(f"Expense Distribution for {month}/{year}")
        plt.show()


        # ---------------- LINE GRAPH ----------------
        # plt.figure(figsize=(8,5))
        # plt.plot(categories, amounts, marker='o', linestyle='-', color='purple')
        # plt.xlabel("Category")
        # plt.ylabel("Amount Spent")
        # plt.title(f"Line Graph - Monthly Expense Trend {month}/{year}")
        # plt.grid(True)
        # plt.show()

