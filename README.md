# Movie CURD API
A simple FastAPI CRUD application without using a database.

#Features

- Create Movie
- Get All Movies
- Get Movie By ID
- Update Movie
- Delete Movie
- Search Movie By Title

# Technologies Used

- FastAPI
- Pydantic
- Uvicorn

# Project Structure
movie_api/
│
├── app/
│   │
│   ├── database/
│   │      └── db.py
│   │
│   ├── models/
│   │      └── movie_model.py
│   │
│   └── routes/
│          └── movie_routes.py
│
├── venv/
│
├── main.py
│
└── README.md

# Installation
# Create Virtual Environment

```bash
py -m venv venv
```
### Install Required Packages

```bash
pip install fastapi uvicorn
``

## Run Project
```bash
py main.py
```
# Swagger Documentation

Open browser:

```text
http://127.0.0.1:8000/docs
```
# API Endpoints

| GET | / | Welcome message |
| GET | /movies | Get all movies |
| GET | /movies/{movie_id} | Get movie by ID |
| POST | /movies | Add a movie |
| PUT | /movies/{movie_id} | Update movie |
| DELETE | /movies/{movie_id} | Delete movie |
| GET | /search | Search movie by title |

---

## Sample Movie Data

```json
{
  "id": 1,
  "title": "Inception",
  "director": "Christopher Nolan",
  "release_year": 2010,
  "rating": 8.8,
  "genre": "Sci-Fi"
}
```
# Status Codes Used

- 200 OK
- 201 Created
- 400 Bad Request
- 404 Not Found

---
