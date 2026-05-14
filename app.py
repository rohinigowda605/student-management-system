from flask import Flask, render_template, request, redirect
import sqlite3

app = Flask(__name__)

def init_db():
    conn = sqlite3.connect('students.db')
    cur = conn.cursor()

    cur.execute("""
        CREATE TABLE IF NOT EXISTS students (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT,
            age TEXT,
            course TEXT
        )
    """)

    conn.commit()
    conn.close()

init_db()

@app.route('/')
def index():
    conn = sqlite3.connect('students.db')
    cur = conn.cursor()

    search = request.args.get('search')

    if search:
        cur.execute("SELECT * FROM students WHERE name LIKE ?", ('%' + search + '%',))
    else:
        cur.execute("SELECT * FROM students")

    students = cur.fetchall()
    conn.close()

    return render_template('index.html', students=students)

@app.route('/add', methods=['POST'])
def add_student():
    name = request.form['name']
    age = request.form['age']
    course = request.form['course']

    conn = sqlite3.connect('students.db')
    cur = conn.cursor()

    cur.execute(
        "INSERT INTO students (name, age, course) VALUES (?, ?, ?)",
        (name, age, course)
    )

    conn.commit()
    conn.close()

    return redirect('/')

@app.route('/delete/<int:id>')
def delete_student(id):
    conn = sqlite3.connect('students.db')
    cur = conn.cursor()

    cur.execute("DELETE FROM students WHERE id=?", (id,))

    conn.commit()
    conn.close()

    return redirect('/')

@app.route('/edit/<int:id>')
def edit_student(id):
    conn = sqlite3.connect('students.db')
    cur = conn.cursor()

    cur.execute("SELECT * FROM students WHERE id=?", (id,))
    student = cur.fetchone()

    conn.close()

    return render_template('edit.html', student=student)

@app.route('/update/<int:id>', methods=['POST'])
def update_student(id):
    name = request.form['name']
    age = request.form['age']
    course = request.form['course']

    conn = sqlite3.connect('students.db')
    cur = conn.cursor()

    cur.execute(
        """
        UPDATE students
        SET name=?, age=?, course=?
        WHERE id=?
        """,
        (name, age, course, id)
    )

    conn.commit()
    conn.close()

    return redirect('/')

if __name__ == '__main__':
    app.run(debug=True)
