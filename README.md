# Student Management System

A full-stack web application for managing student records, built with Python Flask backend and HTML/CSS/JavaScript frontend with SQLite database.

## Features

- Login system with authentication
- Dashboard with student count and quick actions
- Student Records page with table view
- Add new student functionality
- Edit existing student records
- Delete student records with confirmation
- Responsive design with blue/white theme

## Project Structure

```
student_mangement_system/
├── app.py                      # Flask backend
├── requirements.txt            # Dependencies
├── README.md                   # This file
├── templates/                  # HTML templates
│   ├── login.html
│   ├── dashboard.html
│   ├── students.html
│   ├── add_student.html
│   └── edit_student.html
└── static/                     # Static files
    ├── css/
    │   └── style.css
    └── js/
        ├── login.js
        ├── dashboard.js
        ├── students.js
        ├── add_student.js
        └── edit_student.js
```

## How to Run

1. **Install dependencies:**
   ```
   pip install -r requirements.txt
   ```

2. **Run the application:**
   ```
   python app.py
   ```

3. **Access the application:**
   Open your browser and go to `http://localhost:5000`

## Default Credentials

- Username: `admin`
- Password: `admin123`

## Technologies Used

- Backend: Python Flask
- Database: SQLite
- Frontend: HTML, CSS, JavaScript
