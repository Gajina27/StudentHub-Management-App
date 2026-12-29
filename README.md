
# StudentHub – Student Management System

A modern and responsive Student Management System built using Python Flask and SQLite. StudentHub helps manage student records, monitor academic statistics, visualize student data, and generate downloadable reports through an interactive dashboard.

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

### Dashboard – Top Section
![Dashboard Top](screenshots/dashboard-top.png)

### Dashboard – Student Records
![Dashboard Bottom](screenshots/dashboard-bottom.png)

### Add Student Form
![Add Student](screenshots/add-student.png)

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
StudentHub-Management-App/
│
├── app.py
├── requirements.txt
├── .gitignore
├── README.md
│
├── screenshots/
│   ├── dashboard-top.png
│   ├── dashboard-bottom.png
│   └── add-student.png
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

For Windows PowerShell:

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

StudentHub uses SQLite to store student information.

The database and required student table are initialized automatically when the application starts.

## Report Generation

Student records can be downloaded in two formats:

- **CSV:** Export student records for spreadsheet usage and data analysis.
- **PDF:** Generate and download printable student reports.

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

- GitHub: [Gajina27](https://github.com/Gajina27)
- Project Repository: [StudentHub – Student Management System](https://github.com/Gajina27/StudentHub-Management-App)
