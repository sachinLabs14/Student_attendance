import os
from flask import Flask, render_template
from pymongo import MongoClient
from config import Config

app = Flask(__name__)
app.config.from_object(Config)

# Initialize MongoDB Client
client = MongoClient(app.config['MONGO_URI'])
db = client.get_default_database()

# Ensure upload directory exists
os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)

# Register Blueprints
from routes.student_routes import student_bp
from routes.attendance_routes import attendance_bp
from routes.leave_routes import leave_bp
from routes.report_routes import report_bp

app.register_blueprint(student_bp)
app.register_blueprint(attendance_bp)
app.register_blueprint(leave_bp)
app.register_blueprint(report_bp)

@app.route('/')
def dashboard():
    total_students = db.students.count_documents({})
    total_absent = db.attendance.count_documents({'status': 'Absent'})
    total_pending_leaves = db.leave_requests.count_documents({'status': 'Pending'})
    
    # Recent attendance (last 5)
    recent_attendance = db.attendance.find().sort('date', -1).limit(5)
    attendance_data = []
    for att in recent_attendance:
        student = db.students.find_one({'_id': att['student_id']})
        att['student_name'] = student['full_name'] if student else 'Unknown'
        attendance_data.append(att)

    return render_template('dashboard.html', 
                           total_students=total_students, 
                           total_absent=total_absent, 
                           total_pending_leaves=total_pending_leaves,
                           recent_attendance=attendance_data)

if __name__ == '__main__':
    app.run(debug=True)
