from flask import Blueprint, render_template, request, redirect, url_for, flash, jsonify
from bson.objectid import ObjectId
import datetime

attendance_bp = Blueprint('attendance', __name__)

@attendance_bp.route('/attendance')
def index():
    from app import db
    students = list(db.students.find())
    return render_template('attendance.html', students=students)

@attendance_bp.route('/attendance/mark', methods=['POST'])
def mark_attendance():
    from app import db
    data = request.json
    student_id = ObjectId(data['student_id'])
    date = data['date']
    subject_name = data['subject_name']
    class_timing = data['class_timing']
    status = data['status']
    
    # Check for duplicate entry for same student, date, and subject
    existing = db.attendance.find_one({
        'student_id': student_id,
        'date': date,
        'subject_name': subject_name
    })
    
    if existing:
        return jsonify({'success': False, 'message': 'Attendance already marked for this subject and date!'})
    
    db.attendance.insert_one({
        'student_id': student_id,
        'date': date,
        'subject_name': subject_name,
        'class_timing': class_timing,
        'status': status,
        'created_at': datetime.datetime.now()
    })
    
    return jsonify({'success': True, 'message': f'Attendance marked as {status}!'})

@attendance_bp.route('/attendance/summary/<student_id>')
def student_summary(student_id):
    from app import db
    student_id_obj = ObjectId(student_id)
    total_classes = db.attendance.count_documents({'student_id': student_id_obj})
    total_present = db.attendance.count_documents({'student_id': student_id_obj, 'status': 'Present'})
    
    percentage = (total_present / total_classes * 100) if total_classes > 0 else 0
    
    return jsonify({
        'total_classes': total_classes,
        'total_present': total_present,
        'total_absent': total_classes - total_present,
        'percentage': round(percentage, 2)
    })
