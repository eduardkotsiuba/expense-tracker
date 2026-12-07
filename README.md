# Expense Tracker

A simple web application for tracking personal expenses. Built as a learning project with Flask and SQLite.

## Features

- Add an expense with a title, amount, category, and date
- View all expenses and the total amount
- Edit and delete expenses
- Validate required fields and prevent negative amounts
- Store expense data in a local SQLite database

## Technologies

- Python
- Flask
- SQLite
- HTML and CSS
- Jinja2

## Run locally

1. Create a virtual environment:

   ```bash
   python -m venv .venv
   ```

2. Activate it on Windows:

   ```powershell
   .\.venv\Scripts\Activate.ps1
   ```

3. Install the dependencies:

   ```bash
   pip install -r requirements.txt
   ```

4. Start the application:

   ```bash
   python grund.py
   ```

5. Open `http://127.0.0.1:5000` in your browser.

The SQLite database is created locally when the application runs.

## Project structure

```text
expense-tracker/
├── .gitignore
├── README.md
├── db.py
├── grund.py
├── requirements.txt
├── static/
│   ├── 5_123dasa1.jpg
│   └── style.css
└── templates/
    ├── edit.html
    └── index.html
```
## Demo

[Watch the Expense Tracker demo on YouTube](https://youtu.be/UT9fOfQ6GTA)
