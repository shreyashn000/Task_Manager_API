# Task Manager REST API with JWT Authentication

## Project Overview
A RESTful Task Manager API built using Python, Flask, Flask-SQLAlchemy and JWT authentication.

The application allows users to register, log in and securely manage their personal tasks.

## Technologies Used
- Python
- Flask
- Flask-SQLAlchemy
- SQLite
- Flask-JWT-Extended
- Werkzeug
- Postman

## Features
- User registration and login
- JWT-based authentication
- Secure password hashing
- Create, read, update and delete tasks
- User-specific task management
- Input validation
- Proper HTTP status codes
- SQLAlchemy one-to-many relationship

## API Endpoints

### Authentication

| Method | Endpoint | Description |
|---|---|---|
| POST | /api/register | Register user |
| POST | /api/login | Login user |

### Task Management

| Method | Endpoint | Description |
|---|---|---|
| POST | /api/tasks | Create task |
| GET | /api/tasks | Get all tasks |
| GET | /api/tasks/{id} | Get single task |
| PUT | /api/tasks/{id} | Update task |
| DELETE | /api/tasks/{id} | Delete task |

All task endpoints require JWT authentication.

## Installation and Setup

1. Clone or download the project.
2. Open the project directory.
3. Create a virtual environment:

   `python -m venv venv`

4. Activate it:

   `venv\Scripts\activate`

5. Install dependencies:

   `pip install -r requirements.txt`

6. Run the application:

   `python main.py`

7. The API will run at:

   `http://127.0.0.1:5000`

## Authentication

Register a user and log in to receive a JWT access token.

For protected endpoints, provide the token in the Authorization header:

`Authorization: Bearer YOUR_ACCESS_TOKEN`

## Database

SQLite is used for data storage.

SQLAlchemy manages two tables:

- User
- Task

Each task is associated with a specific user through a foreign key.

## Testing

The API was tested using Postman.

Tests include:
- User registration
- User login
- Task creation
- Retrieving all tasks
- Retrieving a single task
- Updating tasks
- Deleting tasks
- Unauthorized access
- Invalid login
- Duplicate registration
- Invalid task input
- User ownership protection

## Project Structure

```text
Task_Manager_API/
├── app/
│   ├── __init__.py
│   ├── extensions.py
│   ├── models.py
│   └── routes.py
├── instance/
├── config.py
├── main.py
├── requirements.txt
├── .gitignore
└── README.md
```

## Author
Developed as a Flask REST API project demonstrating backend development, authentication, database management and RESTful API design.
