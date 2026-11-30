from flask import Flask, render_template, request, redirect, url_for, flash, Response
import sqlite3
from pathlib import Path
from datetime import date, datetime
import csv
import io

app = Flask(__name__)
app.secret_key = "change-this-secret-key"
BASE_DIR = Path(__file__).resolve().parent
DB_PATH = BASE_DIR / "expense.db"

CATEGORIES = ["Food", "Travel", "Education", "Shopping", "Bills", "Health", "Entertainment", "Other"]
PAYMENT_METHODS = ["UPI", "Cash", "Card", "Net Banking", "Other"]

def get_db():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    with get_db() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS expenses (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                amount REAL NOT NULL,
                category TEXT NOT NULL DEFAULT 'Other',
                expense_date TEXT NOT NULL DEFAULT '',
                payment_method TEXT NOT NULL DEFAULT 'UPI',
                notes TEXT DEFAULT ''
            )
        """)
        # Upgrade the original mini-project database without deleting its records.
        columns = {row["name"] for row in conn.execute("PRAGMA table_info(expenses)")}
        upgrades = {
            "expense_date": "TEXT NOT NULL DEFAULT ''",
            "payment_method": "TEXT NOT NULL DEFAULT 'UPI'",
            "notes": "TEXT DEFAULT ''"
        }
        for name, definition in upgrades.items():
            if name not in columns:
                conn.execute(f"ALTER TABLE expenses ADD COLUMN {name} {definition}")
        conn.execute("UPDATE expenses SET expense_date = ? WHERE expense_date IS NULL OR expense_date = ''",
                     (date.today().isoformat(),))
        conn.execute("""
            CREATE TABLE IF NOT EXISTS budgets (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                month TEXT NOT NULL,
                category TEXT NOT NULL,
                amount REAL NOT NULL,
                UNIQUE(month, category)
            )
        """)

@app.template_filter("inr")
def inr(value):
    try:
        return "₹{:,.2f}".format(float(value or 0))
    except (TypeError, ValueError):
        return "₹0.00"

@app.route("/")
def dashboard():
    init_db()
    today = date.today()
    month = request.args.get("month", today.strftime("%Y-%m"))
    with get_db() as conn:
        rows = conn.execute(
            "SELECT * FROM expenses WHERE substr(expense_date,1,7)=? ORDER BY expense_date DESC, id DESC",
            (month,)
        ).fetchall()
        all_rows = conn.execute("SELECT * FROM expenses ORDER BY expense_date").fetchall()
        total_month = sum(r["amount"] for r in rows)
        total_all = sum(r["amount"] for r in all_rows)
        category_rows = conn.execute("""
            SELECT category, SUM(amount) AS total FROM expenses
            WHERE substr(expense_date,1,7)=? GROUP BY category ORDER BY total DESC
        """, (month,)).fetchall()
        daily_rows = conn.execute("""
            SELECT expense_date, SUM(amount) AS total FROM expenses
            WHERE substr(expense_date,1,7)=? GROUP BY expense_date ORDER BY expense_date
        """, (month,)).fetchall()
        monthly_rows = conn.execute("""
            SELECT substr(expense_date,1,7) AS month, SUM(amount) AS total
            FROM expenses GROUP BY substr(expense_date,1,7) ORDER BY month DESC LIMIT 6
        """).fetchall()
        budget_rows = conn.execute("SELECT * FROM budgets WHERE month=?", (month,)).fetchall()
        recent = conn.execute("SELECT * FROM expenses ORDER BY expense_date DESC, id DESC LIMIT 6").fetchall()

    budgets = {r["category"]: r["amount"] for r in budget_rows}
    budget_total = sum(budgets.values())
    remaining = max(budget_total - total_month, 0) if budget_total else 0
    category_labels = [r["category"] for r in category_rows]
    category_values = [round(r["total"], 2) for r in category_rows]
    daily_labels = [r["expense_date"][-2:] for r in daily_rows]
    daily_values = [round(r["total"], 2) for r in daily_rows]
    monthly_labels = [r["month"] for r in reversed(monthly_rows)]
    monthly_values = [round(r["total"], 2) for r in reversed(monthly_rows)]
    budget_data = []
    for cat, amount in budgets.items():
        spent = next((r["total"] for r in category_rows if r["category"] == cat), 0)
        budget_data.append({"category": cat, "amount": amount, "spent": spent,
                            "percent": min(round(spent / amount * 100), 100) if amount else 0})
    return render_template("dashboard.html", month=month, today=today.isoformat(),
        total_month=total_month, total_all=total_all, count=len(rows), budget_total=budget_total,
        remaining=remaining, category_labels=category_labels, category_values=category_values,
        daily_labels=daily_labels, daily_values=daily_values, monthly_labels=monthly_labels,
        monthly_values=monthly_values, recent=recent, budgets=budget_data, categories=CATEGORIES)

@app.route("/add", methods=["POST"])
def add_expense():
    init_db()
    title = request.form.get("title", "").strip()
    try:
        amount = float(request.form.get("amount", "0"))
    except ValueError:
        amount = 0
    category = request.form.get("category", "Other")
    expense_date = request.form.get("expense_date") or date.today().isoformat()
    payment = request.form.get("payment_method", "UPI")
    notes = request.form.get("notes", "").strip()
    if not title or amount <= 0:
        flash("Enter a description and an amount greater than zero.", "error")
        return redirect(url_for("dashboard"))
    if category not in CATEGORIES:
        category = "Other"
    if payment not in PAYMENT_METHODS:
        payment = "Other"
    with get_db() as conn:
        conn.execute("""INSERT INTO expenses(title, amount, category, expense_date, payment_method, notes)
                        VALUES (?, ?, ?, ?, ?, ?)""",
                     (title, amount, category, expense_date, payment, notes))
    flash("Transaction added successfully.", "success")
    return redirect(url_for("dashboard", month=expense_date[:7]))

@app.route("/transactions")
def transactions():
    init_db()
    q = request.args.get("q", "").strip()
    category = request.args.get("category", "")
    month = request.args.get("month", "")
    sql = "SELECT * FROM expenses WHERE 1=1"
    params = []
    if q:
        sql += " AND (title LIKE ? OR notes LIKE ?)"
        params += [f"%{q}%", f"%{q}%"]
    if category in CATEGORIES:
        sql += " AND category=?"
        params.append(category)
    if month:
        sql += " AND substr(expense_date,1,7)=?"
        params.append(month)
    sql += " ORDER BY expense_date DESC, id DESC"
    with get_db() as conn:
        rows = conn.execute(sql, params).fetchall()
    total = sum(r["amount"] for r in rows)
    return render_template("transactions.html", rows=rows, total=total, q=q, category=category,
                           month=month, categories=CATEGORIES)

@app.route("/delete/<int:expense_id>", methods=["POST"])
def delete_expense(expense_id):
    init_db()
    with get_db() as conn:
        conn.execute("DELETE FROM expenses WHERE id=?", (expense_id,))
    flash("Transaction deleted.", "success")
    return redirect(request.referrer or url_for("transactions"))

@app.route("/budget", methods=["POST"])
def save_budget():
    init_db()
    month = request.form.get("month") or date.today().strftime("%Y-%m")
    category = request.form.get("category", "Food")
    try:
        amount = float(request.form.get("amount", "0"))
    except ValueError:
        amount = 0
    if category not in CATEGORIES or amount <= 0:
        flash("Choose a category and enter a valid budget.", "error")
    else:
        with get_db() as conn:
            conn.execute("""INSERT INTO budgets(month, category, amount) VALUES(?,?,?)
                            ON CONFLICT(month, category) DO UPDATE SET amount=excluded.amount""",
                         (month, category, amount))
        flash("Monthly budget saved.", "success")
    return redirect(url_for("dashboard", month=month))

@app.route("/export")
def export_csv():
    init_db()
    with get_db() as conn:
        rows = conn.execute("SELECT title, amount, category, expense_date, payment_method, notes FROM expenses ORDER BY expense_date DESC").fetchall()
    output = io.StringIO()
    writer = csv.writer(output)
    writer.writerow(["Description", "Amount (INR)", "Category", "Date", "Payment method", "Notes"])
    for row in rows:
        writer.writerow(list(row))
    return Response("\ufeff" + output.getvalue(), mimetype="text/csv",
                    headers={"Content-Disposition": "attachment; filename=smartspend_transactions.csv"})

@app.route("/health")
def health():
    return {"status": "ok"}

if __name__ == "__main__":
    init_db()
    app.run(debug=True)
