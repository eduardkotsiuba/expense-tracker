from flask import Flask, render_template, request, redirect, url_for
from db import get_db_connection

app = Flask (__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        title = request.form.get("title", "").strip()
        amount = request.form.get("amount", "").strip()
        category = request.form.get("category", "").strip()
        date = request.form.get("date", "").strip()
        if not title or not amount or not category or not date:
                return "Fill in all the fields", 400
        try:
            amount_number = float(amount)
        except ValueError:
            return "The amount should be a number", 400

        if amount_number < 0:
            return "The amount must be greater than or equal to zero", 400
        
        connection = get_db_connection()
        connection.execute("INSERT INTO expenses (title, amount, category, date) VALUES (?,?,?,?)", (title, amount_number, category, date))
        connection.commit()
        connection.close()
        return redirect(url_for("index"))
    connection = get_db_connection()
    expenses = connection.execute(
        "SELECT * FROM expenses ORDER BY date"
    ).fetchall()
    total = connection.execute(
    "SELECT COALESCE(SUM(amount), 0) FROM expenses"
    ).fetchone()[0]

    connection.close()

    return render_template("index.html", expenses=expenses, total = total)

@app.route("/delete/<int:expense_id>", methods = ["POST"])
def delete_expense(expense_id):
    connection = get_db_connection()
    connection.execute(
        "DELETE FROM expenses WHERE id = ?",
        (expense_id,)
    )
    connection.commit()
    connection.close()
    return redirect(url_for("index"))

@app.route("/edit/<int:expense_id>", methods = ["POST", "GET"])
def edit_expense(expense_id):
    if request.method == "GET":
        connection = get_db_connection()
        expense = connection.execute(
        "SELECT * FROM expenses WHERE id = ?",
        (expense_id,)
        ).fetchone()
        connection.close()

        if expense is None:
            return "Expense not found", 404
        
        return render_template("edit.html", expense=expense)
    if request.method == "POST":
        title = request.form.get("title", "").strip()
        amount = request.form.get("amount", "").strip()
        category = request.form.get("category", "").strip()
        date = request.form.get("date", "").strip()

        if not title or not amount or not category or not date:
            return "Fill in all the fields", 400
        try:
            amount_number = float(amount)
        except ValueError:
            return "The amount should be a number", 400
        
        if amount_number < 0:
            return "The amount must be greater than or equal to zero", 400
        connection = get_db_connection()
        connection.execute(
        "UPDATE expenses SET title = ?, amount = ?, category = ?, date = ? WHERE id = ?",
        (title, amount_number, category, date, expense_id), 
        )
        connection.commit()
        connection.close()
        return redirect(url_for("index"))


if __name__ == "__main__":
    app.run(debug=True)