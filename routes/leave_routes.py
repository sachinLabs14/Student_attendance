from flask import Blueprint, render_template, request, redirect, url_for, flash, current_app, jsonify
from bson.objectid import ObjectId
from werkzeug.utils import secure_filename
import os
import datetime

leave_bp = Blueprint('leave', __name__)

def allowed_file(filename):
    return '.' in filename and \
           filename.rsplit('.', 1)[1].lower() in {'pdf', 'jpg', 'jpeg', 'png'}

@leave_bp.route('/leave')
def index():
    from app import db
    leaves = list(db.leave_requests.find())
    for leave in leaves:
        student = db.students.find_one({'_id': leave['student_id']})
        leave['student_name'] = student['full_name'] if student else 'Unknown'
        
    students = list(db.students.find())
    return render_template('leave.html', leaves=leaves, students=students)

@leave_bp.route('/leave/request', methods=['POST'])
def submit_leave():
    from app import db
    student_id = ObjectId(request.form['student_id'])
    absent_date = request.form['absent_date']
    reason = request.form['reason']
    
    document = request.files.get('document')
    document_path = None
    if document and allowed_file(document.filename):
        filename = secure_filename(f"leave_{datetime.datetime.now().timestamp()}_{document.filename}")
        document_path = os.path.join(current_app.config['UPLOAD_FOLDER'], filename)
        document.save(document_path)
    
    leave_data = {
        'student_id': student_id,
        'absent_date': absent_date,
        'reason': reason,
        'document_path': document_path,
        'status': 'Pending',
        'submitted_at': datetime.datetime.now()
    }
    
    db.leave_requests.insert_one(leave_data)
    flash('Leave request submitted successfully!', 'success')
    return redirect(url_for('leave.index'))

@leave_bp.route('/leave/update/<id>', methods=['POST'])
def update_leave_status(id):
    from app import db
    status = request.form.get('status')
    if status in ['Approved', 'Rejected']:
        db.leave_requests.update_one({'_id': ObjectId(id)}, {'$set': {'status': status}})
        flash(f'Leave request {status}!', 'success')
    return redirect(url_for('leave.index'))
