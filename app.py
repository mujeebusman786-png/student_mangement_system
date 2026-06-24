from flask import Flask, render_template, request, jsonify, redirect, url_for, session
import sqlite3
from werkzeug.security import generate_password_hash, check_password_hash
import os

app = Flask(__name__)
app.secret_key = 'your-secret-key-change-this-in-production'

DATABASE = 'students.db'

def init_db():
    conn = sqlite3.connect(DATABASE)
    cursor = conn.cursor()
    
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            password TEXT NOT NULL
        )
    ''')
    
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS students (
            id TEXT PRIMARY KEY,
            name TEXT NOT NULL,
            department TEXT NOT NULL,
            semester TEXT NOT NULL,
            email TEXT NOT NULL
        )
    ''')
    
    # Add admin user
    cursor.execute('SELECT * FROM users WHERE username = ?', ('admin',))
    if not cursor.fetchone():
        cursor.execute('INSERT INTO users (username, password) VALUES (?, ?)', 
                       ('admin', generate_password_hash('admin123')))
    
    # Add 5 students
    students = [
        ('S101', 'nabiha Khan', 'Computer Science', '6th Semester', 'nabiha224@gmail.com', '1234'),
        ('S102', 'Ayesha', 'Computer Science', '6th Semester', 'ayesha@gmail.com', '5678'),
        ('S103', 'sonia', 'Computer Science', '6th Semester', 'sonia90@gmail.com', '1111'),
        ('S104', 'Fatima', 'Computer Science', '6th Semester', 'fatima@gmail.com', '2222'),
        ('S105', 'abiha batool', 'Computer Science', '6th Semester', 'abihabatool2244@gmail.com', '3333')
    ]
    
    for student_id, name, dept, sem, email, password in students:
        # Add to users table
        cursor.execute('SELECT * FROM users WHERE username = ?', (student_id,))
        if not cursor.fetchone():
            cursor.execute('INSERT INTO users (username, password) VALUES (?, ?)', 
                           (student_id, generate_password_hash(password)))
        
        # Add to students table
        cursor.execute('SELECT * FROM students WHERE id = ?', (student_id,))
        if not cursor.fetchone():
            cursor.execute('''
                INSERT INTO students (id, name, department, semester, email)
                VALUES (?, ?, ?, ?, ?)
            ''', (student_id, name, dept, sem, email))
    
    conn.commit()
    conn.close()

def get_db():
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    return conn

@app.route('/')
def index():
    if 'username' in session:
        return redirect(url_for('dashboard'))
    return render_template('login.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        data = request.get_json() if request.is_json else request.form
        username = data.get('username')
        password = data.get('password')
        
        conn = get_db()
        user = conn.execute('SELECT * FROM users WHERE username = ?', (username,)).fetchone()
        conn.close()
        
        if user and check_password_hash(user['password'], password):
            session['username'] = username
            if request.is_json:
                return jsonify({'success': True, 'redirect': url_for('dashboard')})
            return redirect(url_for('dashboard'))
        else:
            if request.is_json:
                return jsonify({'success': False, 'message': 'Invalid credentials'})
            return render_template('login.html', error='Invalid credentials')
    
    return render_template('login.html')

@app.route('/logout')
def logout():
    session.pop('username', None)
    return redirect(url_for('login'))

@app.route('/dashboard')
def dashboard():
    if 'username' not in session:
        return redirect(url_for('login'))
    return render_template('dashboard.html')

@app.route('/students')
def students():
    if 'username' not in session:
        return redirect(url_for('login'))
    return render_template('students.html')

@app.route('/add-student')
def add_student_page():
    if 'username' not in session:
        return redirect(url_for('login'))
    return render_template('add_student.html')

@app.route('/edit-student/<id>')
def edit_student_page(id):
    if 'username' not in session:
        return redirect(url_for('login'))
    return render_template('edit_student.html', student_id=id)

@app.route('/api/students', methods=['GET'])
def get_students():
    if 'username' not in session:
        return jsonify({'error': 'Unauthorized'}), 401
    
    conn = get_db()
    students = conn.execute('SELECT * FROM students').fetchall()
    conn.close()
    
    return jsonify([dict(student) for student in students])

@app.route('/api/students/<id>', methods=['GET'])
def get_student(id):
    if 'username' not in session:
        return jsonify({'error': 'Unauthorized'}), 401
    
    conn = get_db()
    student = conn.execute('SELECT * FROM students WHERE id = ?', (id,)).fetchone()
    conn.close()
    
    if student:
        return jsonify(dict(student))
    else:
        return jsonify({'error': 'Student not found'}), 404

@app.route('/api/students', methods=['POST'])
def add_student():
    if 'username' not in session:
        return jsonify({'error': 'Unauthorized'}), 401
    
    data = request.get_json()
    conn = get_db()
    
    try:
        conn.execute('''
            INSERT INTO students (id, name, department, semester, email)
            VALUES (?, ?, ?, ?, ?)
        ''', (data['id'], data['name'], data['department'], data['semester'], data['email']))
        conn.commit()
        conn.close()
        return jsonify({'success': True})
    except sqlite3.IntegrityError:
        conn.close()
        return jsonify({'error': 'Student ID already exists'}), 400

@app.route('/api/students/<id>', methods=['PUT'])
def update_student(id):
    if 'username' not in session:
        return jsonify({'error': 'Unauthorized'}), 401
    
    data = request.get_json()
    conn = get_db()
    
    conn.execute('''
        UPDATE students SET name = ?, department = ?, semester = ?, email = ?
        WHERE id = ?
    ''', (data['name'], data['department'], data['semester'], data['email'], id))
    conn.commit()
    conn.close()
    
    return jsonify({'success': True})

@app.route('/api/students/<id>', methods=['DELETE'])
def delete_student(id):
    if 'username' not in session:
        return jsonify({'error': 'Unauthorized'}), 401
    
    conn = get_db()
    conn.execute('DELETE FROM students WHERE id = ?', (id,))
    conn.commit()
    conn.close()
    
    return jsonify({'success': True})

if __name__ == '__main__':
    if not os.path.exists(DATABASE):
        init_db()
    app.run(debug=True)
