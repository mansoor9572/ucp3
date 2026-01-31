from flask import Flask, render_template, request, redirect, url_for, flash
import sqlite3

app = Flask(__name__)
app.secret_key = 'yogi_secret_key'  


def init_db():
    conn = sqlite3.connect('krs_data.db')
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS courses (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            course_name TEXT NOT NULL,
            lecturer TEXT NOT NULL,
            credits INTEGER NOT NULL,
            semester INTEGER NOT NULL
        )
    ''')
    conn.commit()
    conn.close()


init_db()



@app.route('/')
def index():
    conn = sqlite3.connect('krs_data.db')
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM courses ORDER BY semester, course_name")
    data = cursor.fetchall()
    conn.close()
    return render_template('index.html', courses=data)

@app.route('/add', methods=['POST'])
def add_course():
    if request.method == 'POST':
        c_name = request.form['course_name']
        lecturer = request.form['lecturer']
        credits = request.form['credits']
        semester = request.form['semester']

        conn = sqlite3.connect('krs_data.db')
        cursor = conn.cursor()
        cursor.execute("INSERT INTO courses (course_name, lecturer, credits, semester) VALUES (?, ?, ?, ?)",
                       (c_name, lecturer, credits, semester))
        conn.commit()
        conn.close()

        
        flash("Success! New course data has been saved to the database.", "success")
        return redirect(url_for('index'))

@app.route('/edit/<int:id>', methods=['GET', 'POST'])
def edit_course(id):
    conn = sqlite3.connect('krs_data.db')
    cursor = conn.cursor()

    if request.method == 'POST':
        
        c_name = request.form['course_name']
        lecturer = request.form['lecturer']
        credits = request.form['credits']
        semester = request.form['semester']

        cursor.execute("""
            UPDATE courses 
            SET course_name=?, lecturer=?, credits=?, semester=? 
            WHERE id=?
        """, (c_name, lecturer, credits, semester, id))
        conn.commit()
        conn.close()
        
        
        flash("Update Successful! Course data has been modified.", "info")
        return redirect(url_for('index'))
    
    else:
       
        cursor.execute("SELECT * FROM courses WHERE id=?", (id,))
        course_data = cursor.fetchone()
        conn.close()
        return render_template('edit.html', course=course_data)

@app.route('/delete/<int:id>')
def delete_course(id):
    
    conn = sqlite3.connect('krs_data.db')
    cursor = conn.cursor()
    cursor.execute("DELETE FROM courses WHERE id=?", (id,))
    conn.commit()
    conn.close()
    
    flash("Data deleted successfully.", "warning")
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True)