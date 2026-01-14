from flask import Flask, request, jsonify, render_template_string
from core.parser import SQLParser

app = Flask(__name__)
db_engine = SQLParser()

# Ensure table exists on startup
try:
    db_engine.parse("CREATE TABLE students (id:int, name:str, grade:str)")
except:
    pass # Table probably exists

HTML_TEMPLATE = """
<!DOCTYPE html>
<html>
<head><title>PesaDB Student Manager</title></head>
<body>
    <h1>Student Manager</h1>
    
    <h3>Add Student</h3>
    <form action="/add" method="post">
        ID: <input type="number" name="id" required>
        Name: <input type="text" name="name" required>
        Grade: <input type="text" name="grade" required>
        <button type="submit">Add</button>
    </form>

    <h3>Student List</h3>
    <ul>
    {% for student in students %}
        <li>{{ student.id }} - {{ student.name }} (Grade: {{ student.grade }}) 
            <a href="/delete/{{ student.id }}" style="color:red">Delete</a>
        </li>
    {% endfor %}
    </ul>
</body>
</html>
"""

@app.route('/')
def index():
    # Use our DB engine to get data
    students = db_engine.parse("SELECT * FROM students")
    return render_template_string(HTML_TEMPLATE, students=students)

@app.route('/add', methods=['POST'])
def add():
    id_ = request.form['id']
    name = request.form['name']
    grade = request.form['grade']
    # Execute query via our engine
    query = f'INSERT INTO students VALUES ({id_}, "{name}", "{grade}")'
    db_engine.parse(query)
    return "<script>window.location.href='/'</script>"

@app.route('/delete/<id_>')
def delete(id_):
    query = f"DELETE FROM students WHERE id = {id_}"
    db_engine.parse(query)
    return "<script>window.location.href='/'</script>"

if __name__ == '__main__':
    app.run(debug=True, port=5000)