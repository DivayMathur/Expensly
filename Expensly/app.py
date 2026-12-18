from flask import Flask, render_template, request, redirect
import sqlite3

app = Flask(__name__)


def init_db():
    conn = sqlite3.connect("expenses.db")

    conn.execute("CREATE TABLE IF NOT EXISTS expenses (id INTEGER PRIMARY KEY AUTOINCREMENT, title TEXT, amount REAL)")
    conn.commit()
    conn.close()


init_db()


@app.route("/")
def home():
    conn = sqlite3.connect("expenses.db")
    expenses = conn.execute("SELECT * FROM expenses ORDER BY id DESC").fetchall()
    conn.close()

    # Expense amount is stored at index 2: sum them for the dashboard total.
    return render_template("index.html", expenses=expenses, total=sum(e[2] for e in expenses))


@app.route("/add")
def add_page():
    return render_template("form.html", expense=None, page_title="Add")


@app.post("/add-expense")
def add_expense():
    conn = sqlite3.connect("expenses.db")

    conn.execute("INSERT INTO expenses (title, amount) VALUES (?, ?)", (request.form["title"], request.form["amount"]))
    conn.commit()
    conn.close()

    return redirect("/")


@app.route("/edit/<int:id>")
def edit_page(id):
    conn = sqlite3.connect("expenses.db")

    expense = conn.execute("SELECT * FROM expenses WHERE id=?", (id,)).fetchone()
    conn.close()

    return render_template("form.html", expense=expense, page_title="Edit")


@app.post("/update/<int:id>")
def update_expense(id):
    conn = sqlite3.connect("expenses.db")

    conn.execute("UPDATE expenses SET title=?, amount=? WHERE id=?", (request.form["title"], request.form["amount"], id))
    conn.commit()
    conn.close()

    return redirect("/")


@app.route("/delete/<int:id>")
def delete_expense(id):
    conn = sqlite3.connect("expenses.db")

    conn.execute("DELETE FROM expenses WHERE id=?", (id,))
    conn.commit()
    conn.close()

    return redirect("/")


if __name__ == "__main__":
    app.run(debug=True)
