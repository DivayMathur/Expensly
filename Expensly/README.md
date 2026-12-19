# Expensly 💰

Expensly is a simple expense tracker web application built using Python and Flask. It helps users manage their daily expenses by allowing them to add, view, edit, and delete expenses.

The application also automatically calculates the total amount spent.

## 🚀 Features

- View all expenses on the dashboard
- Calculate total expenses automatically
- Add new expenses
- Edit existing expenses
- Delete expenses
- Store expense records using SQLite
- Responsive design for desktop and mobile

## 🛠️ Technologies Used

- **Python** - Backend programming language
- **Flask** - Web framework
- **SQLite** - Database
- **HTML** - Web page structure
- **CSS** - Styling and responsive design
- **Jinja2** - HTML template rendering

## 📁 Project Structure

```text
Expensly/
│
├── app.py
├── requirements.txt
│
├── static/
│   └── style.css
│
├── templates/
│   ├── base.html
│   ├── index.html
│   └── form.html
│
└── README.md
```

The `expenses.db` database file is created automatically when the application initializes the database.

## 🗄️ Database Structure

The application uses SQLite to store expense information.

**Table Name:** expenses

| Column | Data Type | Description |
|--------|-----------|-------------|
| id | INTEGER | Unique expense ID |
| title | TEXT | Name of the expense |
| amount | REAL | Expense amount |

## ⚙️ Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/DivayMathur/Expensly.git
```

### 2. Open the Project Directory

```bash
cd Expensly
```

### 3. Create a Virtual Environment

```bash
python -m venv .venv
```

### 4. Activate the Virtual Environment

For Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Run the Application

```bash
python app.py
```

### 7. Open in Browser

Visit:

http://127.0.0.1:5000

## 📌 How It Works

1. Open the expense dashboard.
2. Click the **Add Expense** button.
3. Enter the expense name.
4. Enter the expense amount.
5. Click **Save Expense**.
6. View the expense on the dashboard.
7. Edit or delete expenses whenever needed.

The total expense amount updates automatically.

## 🔗 Application Routes

| Route | Method | Description |
|-------|--------|-------------|
| `/` | GET | Displays all expenses |
| `/add` | GET | Opens the add expense form |
| `/add-expense` | POST | Saves a new expense |
| `/edit/<id>` | GET | Opens the edit expense form |
| `/update/<id>` | POST | Updates an expense |
| `/delete/<id>` | GET | Deletes an expense |

## 📖 Example

**Expense Name:** Grocery Shopping

**Amount:** 250

After saving, the expense appears on the dashboard and is included in the total expense calculation.

## 📝 Development Notes

- Built using Python and Flask.
- SQLite is used for storing expense records.
- SQL parameters are passed separately to help prevent SQL injection.
- Expense records are displayed with the newest entries first.
- A browser confirmation is shown before deleting an expense.
- Flask debug mode is enabled during local development.
