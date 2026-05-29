from flask import Flask, jsonify,request
from flask_cors import CORS 
import mysql.connector

app = Flask(__name__)
CORS(app)

db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Saleem@786",
    database="grade_tracker"
)

cursor = db.cursor(dictionary=True)

print("Connected to the database successfully!")


def calculate_grade(percentage):
    if percentage >= 90:
        return "A", "Excellent"
    elif percentage >= 75:
        return "B", "Good"
    elif percentage >= 60:
        return "C", "Average"
    elif percentage >= 45:
        return "D", "Below Average"
    else:
        return "F", "Fail"
    


def get_remarks(grade):
    remarks = {
        "A": "Outstanding",
        "B": "Well done",
        "C": "Keep improving",
        "D": "Needs attention",
        "F": "Please seek help"
    }

    return remarks.get(grade, "")
    

@app.route("/students", methods=["GET"])
def get_students():
    cursor = db.cursor(dictionary=True)
    cursor.execute("SELECT * FROM students")
    students = cursor.fetchall()
    cursor.close()
    # db.close()
    return jsonify(students), 200


@app.route("/students/<int:id>", methods=["GET"])
def get_student(id):
    cursor = db.cursor(dictionary=True)
    cursor.execute("SELECT * FROM students WHERE id=%s", (id,))
    student = cursor.fetchone()
    cursor.close()
    # db.close()
    if student:
        return jsonify(student), 200
    return jsonify({"error": "Student not found"}), 404


@app.route("/students", methods=["POST"])
def add_student():
    data = request.json
    name = data.get("name")
    email = data.get("email")

    if not name or not email:
        return jsonify({"error": "Missing fields"}), 400
    try:
        cursor = db.cursor(dictionary=True)
        cursor.execute("INSERT INTO students (name, email) VALUES (%s, %s)", (name, email))
        db.commit()
        cursor.close()
        # db.close()
        return jsonify({"message": "Student created"}), 201
    except mysql.connector.errors.IntegrityError:
        return jsonify({"error": "Duplicate email"}), 409
    

@app.route("/students/<int:id>", methods=["PUT"])
def update_student(id):
    data = request.json
    name = data.get("name")
    email = data.get("email")

    if not name and not email:
        return jsonify({"error": "No fields to update"}), 400

    try:
        cursor = db.cursor(dictionary=True)
        if name and email:
            cursor.execute("UPDATE students SET name=%s, email=%s WHERE id=%s", (name, email, id))
        elif name:
            cursor.execute("UPDATE students SET name=%s WHERE id=%s", (name, id))
        elif email:
            cursor.execute("UPDATE students SET email=%s WHERE id=%s", (email, id))
        db.commit()

        if cursor.rowcount == 0:
            return jsonify({"error": "Student not found"}), 404

        cursor.close()
        # db.close()
        return jsonify({"message": "Student updated Successfully"}), 200

    except mysql.connector.errors.IntegrityError:
        return jsonify({"error": "Duplicate email"}), 409
    

@app.route("/students/<int:id>", methods=["DELETE"])
def delete_student(id):
    cursor = db.cursor(dictionary=True)
    cursor.execute("DELETE FROM students WHERE id=%s", (id,))
    db.commit()

    if cursor.rowcount == 0:
        return jsonify({"error": "Student not found"}), 404

    cursor.close()
    # db.close()
    return jsonify({"message": "Student deleted"}), 200

@app.route("/students/<int:id>/marks", methods=["GET"])
def get_marks(id):

    cursor = db.cursor(dictionary=True)
    cursor.execute("SELECT * FROM marks WHERE student_id=%s", (id,))
    marks = cursor.fetchall()
    for m in marks:
        percentage = (m["score"] / m["max_score"]) * 100
        grade, remark = calculate_grade(percentage)
        m["percentage"] = round(percentage, 2)
        m["grade"] = grade
        m["remark"] = get_remarks(grade)
    cursor.close()
    # db.close()
    return jsonify(marks), 200


@app.route("/students/<int:id>/marks", methods=["POST"])
def add_mark(id):
    data = request.json
    subject = data.get("subject")
    score = data.get("score")
    max_score = data.get("max_score", 100)

    if score is None or score < 0 or score > max_score:
        return jsonify({"error": "Invalid score"}), 400
    
    cursor = db.cursor(dictionary=True)
    cursor.execute("INSERT INTO marks (student_id, subject, score, max_score) VALUES (%s, %s, %s, %s)",
                   (id, subject, score, max_score))
    db.commit()
    cursor.close()
    # db.close()
    return jsonify({"message": "Mark added successfully"}), 201

@app.route("/marks/<int:id>", methods=["DELETE"])
def delete_mark(id):
    cursor = db.cursor(dictionary=True)
    cursor.execute("DELETE FROM marks WHERE id=%s", (id,))
    db.commit()
    cursor.close()
    # db.close()
    return jsonify({"message": "Mark deleted successfully"}), 200


@app.route("/students/<int:id>/report", methods=["GET"])
def student_report(id):
    cursor = db.cursor(dictionary=True)
    cursor.execute("SELECT * FROM marks WHERE student_id=%s", (id,))
    marks = cursor.fetchall()
    if not marks:
        return jsonify({"error": "No marks found"}), 404

    total_percentage = 0
    for m in marks:
        percentage = (m["score"] / m["max_score"]) * 100
        grade, remark = calculate_grade(percentage)
        m["percentage"] = round(percentage, 2)
        m["grade"] = grade
        m["remark"] = remark
        total_percentage += percentage

    avg_percentage = total_percentage / len(marks)
    overall_grade, remark = calculate_grade(avg_percentage)
    status = "Pass" if overall_grade != "F" else "Fail"

    best = max(marks, key=lambda x: x["percentage"])
    weakest = min(marks, key=lambda x: x["percentage"])

    report = {
        "marks": marks,
        "average_percentage": round(avg_percentage, 2),
        "overall_grade": overall_grade,
        "status": status,
        "best_subject": best["subject"],
        "weakest_subject": weakest["subject"]
    }
    cursor.close()
    # db.close()
    return jsonify(report), 200

@app.route("/summary", methods=["GET"])
def summary():
    cursor = db.cursor(dictionary=True)

    cursor.execute("""
        SELECT s.id, s.name,
        AVG(m.score / m.max_score * 100) AS avg_percentage
        FROM students s
        LEFT JOIN marks m ON s.id = m.student_id
        GROUP BY s.id
    """)

    students = cursor.fetchall()

    if not students:
        return jsonify({"error": "No students found"}), 404

    # students having marks only
    valid_students = [s for s in students if s["avg_percentage"] is not None]

    if not valid_students:
        return jsonify({"error": "No marks data available"}), 404

    total_students = len(students)

    class_avg = sum(s["avg_percentage"] for s in valid_students) / len(valid_students)

    grade_counts = {
        "A": 0,
        "B": 0,
        "C": 0,
        "D": 0,
        "F": 0
    }

    pass_count = 0
    fail_count = 0

    for s in valid_students:
        grade, _ = calculate_grade(s["avg_percentage"])

        grade_counts[grade] += 1

        if grade == "F":
            fail_count += 1
        else:
            pass_count += 1

    highest = max(valid_students, key=lambda x: x["avg_percentage"])
    lowest = min(valid_students, key=lambda x: x["avg_percentage"])

    summary = {
        "total_students": total_students,
        "class_average": round(class_avg, 2),
        "grade_distribution": grade_counts,
        "highest_student": {
            "name": highest["name"],
            "average": round(highest["avg_percentage"], 2)
        },
        "lowest_student": {
            "name": lowest["name"],
            "average": round(lowest["avg_percentage"], 2)
        },
        "pass_count": pass_count,
        "fail_count": fail_count
    }

    cursor.close()

    return jsonify(summary), 200




if __name__ == "__main__":
    app.run(debug=True)


