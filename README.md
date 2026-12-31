# Expense Tracker – Django

## Overview
Expense Tracker is a web-based personal finance management application developed using Python and Django. It helps users manage their income, expenses, and account balance through a simple and user-friendly interface.

## Features
- **User Authentication:** User registration, login, and logout functionality.
- **Expense Management:** Add and manage income and expense transactions.
- **Balance Tracking:** Maintain and update available balance and total expenses.
- **Monthly Tracking:** View transactions for the current month.
- **Expense Search:** Search and view expense details.
- **Profile Management:** Maintain individual user financial records.

## Tech Stack
- **Backend:** Python, Django
- **Frontend:** HTML, CSS, JavaScript, Bootstrap
- **Database:** SQLite
- **Tools:** VS Code, Git, GitHub

## Project Structure
```text
Expense-Tracker-Django/
│
├── core/
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
│
├── expense/
│   ├── migrations/
│   ├── models.py
│   ├── views.py
│   ├── urls.py
│   └── templates/
│
├── media/
├── db.sqlite3
└── manage.py
```

## Installation & Setup

1. Clone the repository:
```bash
git clone https://github.com/sheelanayak/Expense-Tracker-Django.git
```

2. Navigate to the project directory:
```bash
cd Expense-Tracker-Django
```

3. Install dependencies:
```bash
pip install django django-bootstrap-v5
```

4. Apply database migrations:
```bash
python manage.py migrate
```

5. Start the development server:
```bash
python manage.py runserver
```

6. Open the application:
```text
http://127.0.0.1:8000/
```

## Learning Outcomes
- Practical experience with Python and Django application development.
- Understanding of Django ORM and database operations.
- Implementation of user authentication and session management.
- Experience with CRUD operations and dynamic web application workflows.

## Author
**Sheela Nayak**

GitHub: https://github.com/sheelanayak
