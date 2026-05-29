API Documentation

URL - http://127.0.0.1:5000/students

-------Getting all the students----------------------

GET Method------ List all students

* Responce * ------ JSON Format

[
    {
        "created_at": "Fri, 29 May 2026 16:33:47 GMT",
        "email": "saleem@gmail.com",
        "id": 1,
        "name": "Shaik Saleem Malik"
    },
    {
        "created_at": "Fri, 29 May 2026 16:56:57 GMT",
        "email": "phani@gmail.com",
        "id": 2,
        "name": "Phani Kumar"
    },
    {
        "created_at": "Fri, 29 May 2026 16:59:17 GMT",
        "email": "kiran@gmail.com",
        "id": 3,
        "name": "Kiran Babu"
    }
]


---------------------Getting Student with Id number-----------------------
Here i am going to check for the student ID 2

GET Method-------- Id no 2


* Responce ---------- JSON Format

{
    "created_at": "Fri, 29 May 2026 16:56:57 GMT",
    "email": "phani@gmail.com",
    "id": 2,
    "name": "Phani Kumar"
}



-------------- Adding Student----------------------

POST Method used to add student data.

* Responce ---------------------JSON

Request

{
    "name" : "Kiran Babu",
    "email" : "kiran@gmail.com"
}


Responce

{
    "message": "Student created"
}


------ Updating Student using Id-------------

PUT method is used to update student with respective ID


Request

{
    "name" : "Kiran Babu",
    "email" : "kiranbabu@gmail.com"
}

Responce

{
    "message": "Student updated Successfully"
}


------------ Deleting student-------------

DELETE Method is used to delete a student

Request

DELETE http://127.0.0.1:5000/students/2

Responce

{
    "message": "Student deleted"
}



------------Adding Marks---------------

POST Method is used to add marks

Request
{ 
    "subject": "English",
    "score": 82,
    "max_score": 100
}


Responce

{
    "message": "Mark added successfully"
}


--------------Student Report---------------

GET Method is used for student reports


Request

GET http://127.0.0.1:5000/students/3/report

Responce

{
    "average_percentage": "75.67",
    "best_subject": "English",
    "marks": [
        {
            "added_on": "Fri, 29 May 2026 17:32:08 GMT",
            "grade": "B",
            "id": 1,
            "max_score": "100.00",
            "percentage": "80.00",
            "remark": "Good",
            "score": "80.00",
            "student_id": 3,
            "subject": "Science"
        },
        {
            "added_on": "Fri, 29 May 2026 17:32:59 GMT",
            "grade": "C",
            "id": 2,
            "max_score": "100.00",
            "percentage": "65.00",
            "remark": "Average",
            "score": "65.00",
            "student_id": 3,
            "subject": "Math"
        },
        {
            "added_on": "Fri, 29 May 2026 17:33:18 GMT",
            "grade": "B",
            "id": 3,
            "max_score": "100.00",
            "percentage": "82.00",
            "remark": "Good",
            "score": "82.00",
            "student_id": 3,
            "subject": "English"
        }
    ],
    "overall_grade": "B",
    "status": "Pass",
    "weakest_subject": "Math"
}



-----------Overall Summary----------------

GET Method is used for Overall Summary

Request

GET http://127.0.0.1:5000/summary

Reponce

{
    "class_average": "75.67",
    "fail_count": 0,
    "grade_distribution": {
        "A": 0,
        "B": 1,
        "C": 0,
        "D": 0,
        "F": 0
    },
    "highest_student": {
        "average": "75.67",
        "name": "Kiran Babu"
    },
    "lowest_student": {
        "average": "75.67",
        "name": "Kiran Babu"
    },
    "pass_count": 1,
    "total_students": 2
}
