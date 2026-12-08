# Book Directory API

A small REST API for managing an in-memory collection of books. It is built with FastAPI and exposes endpoints for listing, retrieving, creating, updating, and deleting books.

## Features

- View all books or retrieve a book by title
- Add a new book
- Update an existing book
- Delete a book
- Built-in interactive API documentation
- Health check endpoint

## Requirements

- Python 3.9 or newer
- `pip`

## Installation

Clone the repository and enter the project directory:

```powershell
cd C:\path\to\BookApi
```

Create and activate a virtual environment:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
```

Install the dependencies:

```powershell
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

## Running the API

Start the FastAPI development server:

```powershell
uvicorn main:app --reload
```

The API will be available at:

- API: `http://127.0.0.1:8000`
- Swagger UI: `http://127.0.0.1:8000/docs`
- ReDoc: `http://127.0.0.1:8000/redoc`

## API Endpoints

| Method | Endpoint | Description |
| --- | --- | --- |
| `GET` | `/` | Welcome message |
| `GET` | `/health` | Health check |
| `GET` | `/books` | Get all books |
| `GET` | `/books/{title}` | Get a book by title |
| `POST` | `/books` | Add a book |
| `PUT` | `/books/{title}` | Replace an existing book |
| `DELETE` | `/books/{title}` | Delete a book |

### Example request

```powershell
Invoke-RestMethod -Method Post `
  -Uri "http://127.0.0.1:8000/books" `
  -ContentType "application/json" `
  -Body '{"title":"Clean Code","author":"Robert C. Martin","year":2008}'
```

## Book Format

```json
{
  "title": "Clean Code",
  "author": "Robert C. Martin",
  "year": 2008
}
```

## Data Storage

Books are stored in memory in `main.py`. All changes are lost when the server restarts.
