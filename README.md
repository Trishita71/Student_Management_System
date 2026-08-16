# Student Management System (Python + JSON)

A console-based Student Management System built with Python OOP, allowing you to manage students, courses, enrollments and grades — with data persistence via JSON.

## ✨ Features

- Add new students and courses
- Enroll students in courses
- Add/update grades for enrolled students
- View student and course details
- Save all data to `New_file.json` and load it back

## 🏗️ Structure

- **`person`** — Base class (name, age, address)
- **`Student`** — Inherits from `person`; tracks student ID, grades and enrolled courses
- **`Course`** — Tracks course name, code, instructor and enrolled students

## 🛠️ Tech Stack

- Python
- JSON (for data storage)

## ▶️ How to Run

```bash
git clone https://github.com/<your-username>/<repo-name>.git
cd <repo-name>
python student_management.py
```

## 📁 Repository Structure

```
.
├── student_management.py
├── New_file.json      # generated after saving data
└── README.md
```

## 👤 Author

Trishita Paul — Department of CSE, International Islamic University Chittagong (IIUC)

## License 

This project is for academic purpose. 
