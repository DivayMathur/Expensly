# Expensly

Expensly is a simple expense tracker web application. It lets you add, view, edit, and delete expenses and automatically calculates the total amount spent.

## Features

- View all expenses on the dashboard
- See the total expense amount
- Add a new expense
- Edit an existing expense
- Delete an expense
- Store expense data in SQLite
- Responsive interface for desktop and mobile

## Technologies Used

- **Python** - Application language
- **Flask** - Web server and routing framework
- **SQLite** - Local database
- **HTML / Jinja** - Page templates
- **CSS** - Styling and responsive layout

## Project Structure

```text
Expensly/
|-- app.py                # Routes and database operations
|-- expenses.db           # SQLite database
|-- requirements.txt      # Python dependencies
|-- static/
|   `-- style.css         # Website styling
`-- templates/
    |-- base.html         # Common page layout
    |-- index.html        # Expense dashboard
    `-- form.html         # Add/edit expense form
```

## Database Structure

The application creates an SQLite table named `expenses` with these columns:

| Column | Data Type | Purpose |
| --- | --- | --- |
| `id` | INTEGER | Unique expense ID |
| `title` | TEXT | Expense name |
| `amount` | REAL | Expense amount |

The database file is created automatically as `expenses.db` in the project folder.

## Run the Project Locally

### 1. Open the project in a terminal

```powershell
cd C:\Users\ASUS\OneDrive\Desktop\Expensly
```

### 2. Create a virtual environment

```powershell
python -m venv .venv
```

### 3. Activate the virtual environment

```powershell
.\.venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```powershell
pip install -r requirements.txt
```

### 5. Start the application

```powershell
python app.py
```

### 6. Open the website

Visit:

```text
http://127.0.0.1:5000
```

## How It Works

| Page / Route | Method | Purpose |
| --- | --- | --- |
| `/` | GET | Shows all expenses and the total |
| `/add` | GET | Opens the add-expense form |
| `/add-expense` | POST | Saves a new expense |
| `/edit/<id>` | GET | Opens the edit form for an expense |
| `/update/<id>` | POST | Updates an existing expense |
| `/delete/<id>` | GET | Deletes an expense |

## Example Usage

1. Open the dashboard.
2. Click **Add expense**.
3. Enter an expense name, such as `Grocery shopping`.
4. Enter an amount, such as `25.50`.
5. Click **Save expense**.
6. Use the edit or delete icon to manage the saved expense.

## Development Notes

- Debug mode is enabled so code changes reload the server automatically.
- SQL parameters are passed separately to help prevent SQL injection.
- Expense records are shown newest first.
- The delete action asks for confirmation in the browser.
