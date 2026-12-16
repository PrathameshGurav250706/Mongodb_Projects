# Mongodb_Projects

# Student Record Management System

A beginner-friendly Student Record Management System built using Python and MongoDB. This project allows users to manage student records through CRUD operations.

## Features

- Add new student records
- Display all students
- Search students by ID
- Update student information
- Delete student records
- Menu-driven interface

## Technologies Used

- Python
- MongoDB
- PyMongo

## Project Structure

StudentManagementSystem/
│
├── main.py
└── README.md

## Database Structure

**Database:** StudentDB

**Collection:** students

Example document:

```json
{
    "student_id": 101,
    "name": "Rahul",
    "age": 21,
    "course": "Computer Science",
    "marks": 85
}
```

## Installation and Setup

### 1. Install Python

Download Python from:
https://www.python.org/

### 2. Install MongoDB

Install MongoDB Community Server and MongoDB Compass.

### 3. Install PyMongo

Run this command:

```bash
pip install pymongo
```

### 4. Run the Project

Make sure MongoDB is running, then execute:

```bash
python main.py
```

## Project Menu

1. Add Student
2. Display All Students
3. Search Student
4. Update Student
5. Delete Student
6. Exit

## Learning Outcomes

- Learned Python-MongoDB connectivity.
- Understood MongoDB databases and collections.
- Practised CRUD operations.
- Learned to use PyMongo.
- Improved Python programming skills.

---
