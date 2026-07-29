# TaskFlow — Django Todo App

A clean, full-featured todo app built with Django. Includes user accounts (register/login/logout),
task creation with priority levels and due dates, filtering (all/active/completed), and a
custom-styled Bootstrap 5 frontend.

## Features
- User registration & login (each user only sees their own tasks)
- Create, edit, delete, and mark tasks complete
- Priority levels (Low / Medium / High) with color-coded badges
- Due dates
- Filter tasks by All / Active / Completed
- Progress bar showing completion rate
- Responsive, modern UI (Bootstrap 5 + custom CSS)

## Tech Stack
- Python 3 / Django 6
- SQLite (default, no setup needed)
- Bootstrap 5 + Bootstrap Icons (via CDN)

## Local Setup

1. **Clone or unzip the project**, then move into the folder:
   ```bash
   cd todo_django
   ```

2. **Create a virtual environment:**
   ```bash
   python3 -m venv venv
   source venv/bin/activate      # Windows: venv\Scripts\activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Apply migrations:**
   ```bash
   python manage.py migrate
   ```

5. **(Optional) Create an admin user** to access `/admin/`:
   ```bash
   python manage.py createsuperuser
   ```

6. **Run the development server:**
   ```bash
   python manage.py runserver
   ```

7. Open **http://127.0.0.1:8000/** in your browser.

## Project Structure
```
todo_django/
├── manage.py
├── requirements.txt
├── todoproject/       # project settings & root urls
├── todos/             # main app: Task model, views, urls
├── accounts/          # registration app
├── templates/          # HTML templates (base, home, tasks, auth)
└── static/css/         # custom CSS
```
