from flask import Flask, render_template, request
import sqlite3

app = Flask(__name__)

# Create database table (if not exists)
def init_db():
    conn = sqlite3.connect('students.db')
    c = conn.cursor()
    c.execute('''
        CREATE TABLE IF NOT EXISTS students (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            student_id TEXT NOT NULL,
            phone TEXT NOT NULL
        )
    ''')
    conn.commit()
    conn.close()

@app.route('/')
def form():
    return render_template('form.html')

@app.route('/submit', methods=['POST'])
def submit():
    student_id = request.form['student_id']
    phone = request.form['phone']

    # Store into database
    conn = sqlite3.connect('students.db')
    c = conn.cursor()
    c.execute("INSERT INTO students (student_id, phone) VALUES (?, ?)", (student_id, phone))
    conn.commit()
    conn.close()

    return f"Data Saved Successfully!<br>Student ID: {student_id}<br>Phone: {phone}"

if __name__ == "__main__":
    init_db()
    app.run(debug=True)
