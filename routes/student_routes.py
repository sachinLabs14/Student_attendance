from flask import Blueprint, render_template, request, redirect, url_for, flash, current_app
from bson.objectid import ObjectId
from werkzeug.utils import secure_filename
import os
import datetime

student_bp = Blueprint('students', __name__)

def allowed_file(filename):
    return '.' in filename and \
           filename.rsplit('.', 1)[1].lower() in {'jpg', 'jpeg', 'png'}

@student_bp.route('/students')
def index():
    from app import db
    students = list(db.students.find())
    return render_template('students.html', students=students)

@student_bp.route('/students/add', methods=['GET', 'POST'])
def add_student():
    from app import db
    if request.method == 'POST':
        full_name = request.form['full_name']
        phone = request.form['phone']
        address = request.form['address']
        department = request.form['department']
        class_name = request.form['class_name']
        section = request.form['section']
        semester = request.form['semester']
        
        photo = request.files.get('photo')
        photo_path = None
        if photo and allowed_file(photo.filename):
            filename = secure_filename(f"{datetime.datetime.now().timestamp()}_{photo.filename}")
            photo_path = os.path.join(current_app.config['UPLOAD_FOLDER'], filename)
            photo.save(photo_path)
        
        student_data = {
            'full_name': full_name,
            'photo_path': photo_path,
            'phone': phone,
            'address': address,
            'department': department,
            'class_name': class_name,
            'section': section,
            'semester': semester,
            'created_at': datetime.datetime.now()
        }
        
        db.students.insert_one(student_data)
        flash('Student added successfully!', 'success')
        return redirect(url_for('students.index'))
    
    return render_template('students.html', show_modal=True)

@student_bp.route('/students/edit/<id>', methods=['GET', 'POST'])
def edit_student(id):
    from app import db
    student = db.students.find_one({'_id': ObjectId(id)})
    if request.method == 'POST':
        full_name = request.form['full_name']
        phone = request.form['phone']
        address = request.form['address']
        department = request.form['department']
        class_name = request.form['class_name']
        section = request.form['section']
        semester = request.form['semester']
        
        update_data = {
            'full_name': full_name,
            'phone': phone,
            'address': address,
            'department': department,
            'class_name': class_name,
            'section': section,
            'semester': semester
        }
        
        photo = request.files.get('photo')
        if photo and allowed_file(photo.filename):
            filename = secure_filename(f"{datetime.datetime.now().timestamp()}_{photo.filename}")
            photo_path = os.path.join(current_app.config['UPLOAD_FOLDER'], filename)
            photo.save(photo_path)
            update_data['photo_path'] = photo_path
            
        db.students.update_one({'_id': ObjectId(id)}, {'$set': update_data})
        flash('Student updated successfully!', 'success')
        return redirect(url_for('students.index'))
    
    return render_template('students.html', student=student, edit_mode=True)

@student_bp.route('/students/delete/<id>', methods=['POST'])
def delete_student(id):
    from app import db
    db.students.delete_one({'_id': ObjectId(id)})
    flash('Student deleted successfully!', 'danger')
    return redirect(url_for('students.index'))
