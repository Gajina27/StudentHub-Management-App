# Student Management System

A professional Student Management System built using Python Flask and SQLite with a clean, responsive dashboard.

## Features

- Dashboard with student statistics
- Add new student records
- View all student details
- Edit existing student information
- Delete student records
- Search students
- SQLite database integration
- Responsive user interface

## Technologies Used

- Python
- Flask
- SQLite
- HTML
- CSS

## Project Structure

```text
Student-Management-System/
│
├── app.py
├── requirements.txt
├── .gitignore
│
├── templates/
│   ├── base.html
│   ├── index.html
│   └── student_form.html
│
└── static/
    └── css/
        └── style.css
```

## Installation and Setup

1. Clone the repository:

```bash
git clone https://github.com/Gajina27/StudentHub-Management-App.git
```

2. Navigate to the project folder:

```bash
cd StudentHub-Management-App
```

3. Create a virtual environment:

```bash
python -m venv venv
```

4. Activate the virtual environment on Windows:

```powershell
.\venv\Scripts\Activate
```

5. Install dependencies:

```bash
pip install -r requirements.txt
```

6. Run the application:

```bash
python app.py
```

7. Open your browser and visit:

```text
http://127.0.0.1:5000
```

## Database

The application uses SQLite. The database and student table are initialized automatically when the application starts.

## Project Purpose

This project was developed to practice Python Flask web development, database integration, and CRUD operations.

## Author

**Gajina S**

GitHub: https://github.com/Gajina27