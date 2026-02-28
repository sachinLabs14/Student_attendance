from flask import Blueprint, render_template, request, redirect, url_for, flash, jsonify
from bson.objectid import ObjectId
import datetime

report_bp = Blueprint('reports', __name__)

@report_bp.route('/reports')
def index():
    from app import db
    students = list(db.students.find())
    return render_template('reports.html', students=students)

@report_bp.route('/reports/student/<student_id>')
def student_report(student_id):
    from app import db
    student = db.students.find_one({'_id': ObjectId(student_id)})
    if not student:
        flash('Student not found!', 'danger')
        return redirect(url_for('reports.index'))
    
    attendance = list(db.attendance.find({'student_id': ObjectId(student_id)}).sort('date', -1))
    total_classes = len(attendance)
    total_present = sum(1 for a in attendance if a['status'] == 'Present')
    total_absent = total_classes - total_present
    percentage = (total_present / total_classes * 100) if total_classes > 0 else 0
    
    leaves = list(db.leave_requests.find({'student_id': ObjectId(student_id)}).sort('absent_date', -1))
    
    return render_template('reports.html', 
                           student=student, 
                           attendance=attendance, 
                           total_classes=total_classes,
                           total_present=total_present,
                           total_absent=total_absent,
                           percentage=round(percentage, 2),
                           leaves=leaves,
                           report_type='individual')

@report_bp.route('/reports/class', methods=['GET', 'POST'])
def class_report():
    from app import db
    students = list(db.students.find())
    
    class_name = request.args.get('class_name')
    if class_name:
        class_students = list(db.students.find({'class_name': class_name}))
    else:
        class_students = students
        
    summary_data = []
    total_present_overall = 0
    total_classes_overall = 0
    
    for student in class_students:
        att_count = db.attendance.count_documents({'student_id': student['_id']})
        pres_count = db.attendance.count_documents({'student_id': student['_id'], 'status': 'Present'})
        total_present_overall += pres_count
        total_classes_overall += att_count
        
        perc = (pres_count / att_count * 100) if att_count > 0 else 0
        summary_data.append({
            'full_name': student['full_name'],
            'total_classes': att_count,
            'total_present': pres_count,
            'percentage': round(perc, 2)
        })
        
    avg_percentage = (total_present_overall / total_classes_overall * 100) if total_classes_overall > 0 else 0
        
    return render_template('reports.html', 
                           summary_data=summary_data, 
                           avg_percentage=round(avg_percentage, 2),
                           report_type='class')

@report_bp.route('/reports/absents')
def absent_list():
    from app import db
    date = request.args.get('date', datetime.date.today().isoformat())
    absentees = list(db.attendance.find({'status': 'Absent', 'date': date}))
    
    report_data = []
    for abs_att in absentees:
        student = db.students.find_one({'_id': abs_att['student_id']})
        leave_req = db.leave_requests.find_one({
            'student_id': abs_att['student_id'],
            'absent_date': abs_att['date']
        })
        
        report_data.append({
            'full_name': student['full_name'] if student else 'Unknown',
            'date': abs_att['date'],
            'subject': abs_att['subject_name'],
            'reason': leave_req['reason'] if leave_req else 'No reason provided',
            'document_path': leave_req['document_path'] if leave_req else None
        })
        
    return render_template('reports.html', report_data=report_data, report_type='absents', date=date)
