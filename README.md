# FastAPI Learning Project

## 1. Project Description

This project is created to learn and practice FastAPI.

It covers basic concepts of backend development using Python and FastAPI.

## 2. Technologies Used

- Python 3.12
- FastAPI
- Uvicorn
- Pydantic
- VS Code

## 3. Installation

Install the required packages:

```bash
pip install fastapi uvicorn
```

## 4. How to Run the Project

Run the FastAPI application using:

```bash
python -m uvicorn (filename):app --reload
```

Open the browser:

http://127.0.0.1:8000/docs

## 5. API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | /books/{book_id} | Get book details |

## 6. Example Request

```http
GET /books/1001
```

## 7. Example Response

```json
{
    "Book ID": "1001",
    "Book Name": "Python"
}
```

## 8. Learning Progress

- FastAPI basics
- Path Parameters
- Pydantic basics
- Query Parameters