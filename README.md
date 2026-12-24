
# StudentHub – Student Management System

A modern and responsive Student Management System built using Python Flask and SQLite. StudentHub provides an interactive dashboard to manage student records, monitor statistics, visualize academic data, and export reports.

## Features

- Interactive dashboard with student statistics
- Add new student records
- View all student details
- Edit existing student information
- Delete student records
- Search student records
- Department-wise student distribution
- Year-wise student analytics
- Interactive charts using Chart.js
- Export student records to CSV
- Generate and download PDF reports
- SQLite database integration
- Responsive and modern user interface

## Dashboard Preview

The dashboard provides:
- Total student count
- Department statistics
- Database status
- Department distribution chart
- Year-wise student chart
- Student records management table

## Technologies Used

- Python
- Flask
- SQLite
- HTML5
- CSS3
- JavaScript
- Chart.js
- ReportLab

## Project Structure

```text
Student-Management-System/
│
├── app.py
├── requirements.txt
├── .gitignore
├── README.md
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

### 1. Clone the Repository

```bash
git clone https://github.com/Gajina27/StudentHub-Management-App.git
```

### 2. Navigate to the Project Folder

```bash
cd StudentHub-Management-App
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

### 4. Activate the Virtual Environment

For Windows:

```powershell
.\venv\Scripts\Activate.ps1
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

```text
http://127.0.0.1:5000
```

## Database

StudentHub uses SQLite for storing student information.

The database and required student table are initialized automatically when the application starts.

## Report Generation

Student records can be downloaded in two formats:

- CSV – for spreadsheet usage and data analysis.
- PDF – for printable student reports.

## Project Purpose

This project was developed to gain practical experience in Python Flask web development, database management, CRUD operations, data visualization, and report generation.

## Future Enhancements

- User authentication and login
- Role-based access control
- Student profile images
- Advanced filtering and sorting
- Cloud deployment

## Author

**Gajina S**

GitHub: [Gajina27](https://github.com/Gajina27)

Project Repository: [StudentHub Management App](https://github.com/Gajina27/StudentHub-Management-App)
