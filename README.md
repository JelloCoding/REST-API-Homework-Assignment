# Student Management API

A REST API built with FastAPI and SQLite for managing student records. You can create, read, update, delete, and filter students by major or GPA.

## Installation

1. Install dependencies:

pip install -r requirements.txt

2. Start the server:

uvicorn main:app --reload

The API will be available at `http://localhost:8000`

## API Endpoints

- **GET** `/students` — Get all students — `200`
- **GET** `/students/{student_id}` — Get a student by ID — `200, 404`
- **POST** `/students` — Create a new student — `201, 400`
- **PUT** `/students/{student_id}` — Update a student — `200, 404, 400`
- **DELETE** `/students/{student_id}` — Delete a student — `200, 404`
- **GET** `/students/by-major?major=` — Filter students by major — `200`
- **GET** `/students/by-gpa?min_gpa=` — Filter students by minimum GPA — `200, 400`

## Testing Instructions

1. To test the API, start the server and go to `http://localhost:8000/docs` in your browser. 

2. Now you should see the FastAPI UI where you can run each endpoint.

init_database() - Creates the students table automatically on startup so there is nothing more to set.

## Example Usage

Get all students - send a GET request to http://localhost:8000/students

it will return something like this:

{
  "students": [
    {
      "id": 1,
      "name": "Alice Johnson",
      "email": "alice.johnson@university.edu",
      "major": "Computer Science",
      "gpa": 3.7,
      "enrollment_year": 2022
    }
  ],
  "count": 1
}

Create a new student - send a POST request to http://localhost:8000/students with this as the body:

{
  "name": "Carol White",
  "email": "carol.white@university.edu",
  "major": "Physics",
  "gpa": 3.9,
  "enrollment_year": 2023
}

it gives back the created student with an id assigned to them.

Filter by GPA - send a GET request to http://localhost:8000/students/by-gpa?min_gpa=3.5

it returns all students with a GPA of 3.5 or higher along with the count.

{
  "students": [
    {
      "id": 1,
      "name": "Alice Johnson",
      "email": "alice.johnson@university.edu",
      "major": "Computer Science",
      "gpa": 3.7,
      "enrollment_year": 2022
    }
  ],
  "count": 1,
  "min_gpa": 3.5
}

## Sources
- https://fastapi.tiangolo.com/tutorial/query-params/
- https://fastapi.tiangolo.com/tutorial/path-params/
- https://fastapi.tiangolo.com/tutorial/handling-errors/
- https://fastapi.tiangolo.com/tutorial/body/
