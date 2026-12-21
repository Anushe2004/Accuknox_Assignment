from flask import Flask, jsonify

app = Flask(__name__)

students = []
students.append({
    "student_id": 1,
    "name": "Arun",
    "score": 85
})

students.append({
    "student_id": 2,
    "name": "Swetha",
    "score": 95
})

students.append({
    "student_id": 3,
    "name": "Kavitha",
    "score": 69
})

students.append({
    "student_id": 4,
    "name": "Ram",
    "score": 79
})

students.append({
    "student_id": 5,
    "name": "Gopal",
    "score": 57
})




@app.route('/students', methods=['GET'])
def get_students():
    return jsonify(students)

if __name__ == '__main__':
    app.run(debug=True, port=5000)
