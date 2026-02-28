# Student Attendance Management System

A complete web application built with Flask and MongoDB to manage student attendance, leave requests, and reports.

## Features
- **Student CRUD**: Manage student profiles with photo uploads.
- **Attendance Module**: Mark daily attendance with duplicate prevention.
- **Leave Management**: Submit and approve/reject leave applications with document support.
- **Reports**: Generate individual, class-wise, and daily absentee reports.

## Tech Stack
- **Backend**: Python, Flask, PyMongo
- **Database**: MongoDB
- **Frontend**: HTML5, Bootstrap 5, Vanilla JavaScript

## Setup Instructions

1. **Install Dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

2. **Database Configuration**:
   - Ensure MongoDB is running locally or set your `MONGO_URI` in `config.py`.

3. **Run the Application**:
   ```bash
   python app.py
   ```

4. **Access the App**:
   - Open `http://127.0.0.1:5000` in your web browser.

## Project Structure
- `app.py`: Application entry point.
- `config.py`: Configuration settings.
- `models/`: Database models (handled via PyMongo in routes).
- `routes/`: Flask blueprints for different modules.
- `templates/`: Jinja2 HTML templates.
- `static/`: CSS, JS, and uploaded files.

  #USER ID=sachinLabs14
