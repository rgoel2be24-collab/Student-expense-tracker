# 💰 SmartSpend – Student Expense Tracker

**A smart and intuitive personal finance management web application designed to help students track expenses, manage monthly budgets, and understand their spending habits.**

SmartSpend is a Python Flask-based expense tracking application that provides a centralized dashboard for monitoring daily expenses, analyzing spending patterns, managing category-wise budgets, and exporting financial records.

---

## ✨ Features

### 📊 Interactive Dashboard
- View monthly and overall spending summaries.
- Monitor total expenses and transaction counts.
- Visualize spending patterns through interactive charts.
- Analyze category-wise expenses.
- Track daily and monthly spending trends.
- View recently added transactions.

### 💳 Expense Management
- Add new expense records.
- Record expense descriptions, amounts, categories, dates, and payment methods.
- Organize transactions by spending category.
- Delete unwanted transactions.

### 🎯 Budget Management
- Set monthly budgets for different expense categories.
- Monitor spending against allocated budgets.
- View remaining budget amounts.
- Track category-wise budget utilization.

### 🔍 Transaction Management
- View recorded transactions.
- Search transactions by description or notes.
- Filter transactions by category and month.
- Calculate total spending for filtered transactions.

### 📥 Data Export
- Export transaction records into CSV format.
- Download financial records for further analysis in spreadsheet applications.

### 🗄️ Database Management
- Uses SQLite for persistent data storage.
- Automatically initializes required database tables.
- Supports database upgrades while preserving existing expense records.

---

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| Flask | Web application framework |
| SQLite | Database management |
| HTML5 | Web page structure |
| CSS3 | Styling and responsive layout |
| JavaScript | Frontend functionality |
| Chart.js | Interactive data visualization |
| Jinja2 | Dynamic HTML templating |

---

## 📁 Project Structure

```text
Student-expense-tracker/
│
├── app.py
│
├── expense.db
│
├── requirements.txt
│
├── templates/
│   ├── base.html
│   ├── dashboard.html
│   ├── transactions.html
│   ├── index.html
│   └── expenses.html
│
├── static/
│   ├── style.css
│   ├── index.css
│   └── expenses.css
│
└── README.md
```

*Note: The exact files in the folders may vary depending on the latest project version.*

---

## ⚙️ Installation and Setup

Follow these steps to run SmartSpend locally.

### 1. Clone the Repository

```bash
git clone https://github.com/rgoel2be24-collab/Student-expense-tracker.git
```

### 2. Navigate to the Project Directory

```bash
cd Student-expense-tracker
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

### 4. Activate the Virtual Environment

**Windows PowerShell:**

```powershell
.\venv\Scripts\Activate.ps1
```

If PowerShell blocks script execution, run:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
```

Then activate the environment again.

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Run the Application

```bash
python app.py
```

### 7. Open in Your Browser

Visit:

```text
http://127.0.0.1:5000
```

The application will initialize its SQLite database automatically when required.

---

## 📈 How It Works

1. **Add Expenses:** Enter an expense description, amount, category, date, and payment method.
2. **Analyze Spending:** View spending summaries and graphical representations on the dashboard.
3. **Set Budgets:** Define monthly spending limits for different categories.
4. **Monitor Transactions:** Search and filter your expense history.
5. **Export Records:** Download your transaction history as a CSV file.

---

## 🎯 Project Objective

The primary objective of SmartSpend is to encourage better financial awareness and responsible spending habits among students.

By combining expense tracking, budget management, and visual analytics in one application, SmartSpend makes it easier to understand where money goes and make informed financial decisions.

---

## 🔮 Future Enhancements

Potential improvements for future versions include:

- User registration and secure authentication.
- Income tracking and savings analysis.
- Expense editing functionality.
- Advanced financial reports.
- Spending alerts and budget notifications.
- Recurring expense management.
- Improved mobile responsiveness.
- PDF report generation.

---

## 👨‍💻 Developer

**Rushil Goel**

GitHub: [@rgoel2be24-collab](https://github.com/rgoel2be24-collab)

Project: [Student Expense Tracker – SmartSpend](https://github.com/rgoel2be24-collab/Student-expense-tracker)

---

## 📄 License

This project is available under the MIT License if an MIT license is added to the repository. Otherwise, refer to the repository's existing license terms.

---

**SmartSpend – Track Better. Spend Smarter. Save More.**
