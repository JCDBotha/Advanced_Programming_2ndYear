![Lesson 3 diagram](C:/NGPRO262/Advanced_Programming_2ndYear/Images/LE_1.3.png)

# Lesson 3 – FastAPI with SQLite

This project demonstrates how to build a simple **REST API** using **FastAPI** and **SQLite**.  
The goal is to understand how an API interacts with a database through **CRUD operations** (Create, Read, Update, Delete).

---

## What this project does
- **FastAPI** handles routes and incoming requests.  
- **Pydantic** validates input data.  
- **SQLite** stores user information in a local database file.  
- **Uvicorn** runs the application server.  

---

## Project structure
```
Les_3/
│
├── db.py          # Database connection and table creation
├── main.py        # FastAPI app with CRUD routes
└── venv/          # Virtual environment
```

---

## How to run
1. Activate the virtual environment:
   ```powershell
   venv\Scripts\activate
   ```
2. Install dependencies:
   ```powershell
   pip install fastapi uvicorn "pydantic[email]"
   ```
3. Start the server:
   ```powershell
   python -m uvicorn main:app --reload
   ```
4. Open in your browser:
   - `http://127.0.0.1:8000` → Welcome message  
   - `http://127.0.0.1:8000/docs` → Interactive API documentation  

---

## Endpoints
- `POST /users` → Create a new user  
- `GET /users` → Retrieve all users  
- `PUT /users/{id}` → Update an existing user  
- `DELETE /users/{id}` → Delete a user  

---

## Learning outcomes
- How to connect FastAPI with a database.  
- How to validate data with Pydantic.  
- How to implement CRUD functionality in a real project.  

---

