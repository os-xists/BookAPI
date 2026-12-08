from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI(title="Book Directory API")

class BookCreate(BaseModel):
    title: str
    author: str
    year: int

books = [
    {"title": "Things Fall Apart", "author": "Chinua Achebe", "year": "1958", "age":12},
    {"title": "Purple Hibiscus", "author": "Chimamanda Ngozi Adichie", "year": 2003},
    {"title": "The Alchemist", "author": "Paulo Coelho", "year": 1988},
    {"title": "Atomic Habits", "author": "James Clear", "year": 2018},
    {"title": "Rich Dad Poor Dad", "author": "Robert Kiyosaki", "year": 1997},
]

@app.get("/")
def home():
    return {"message": "Welcome to the Book Directory API"}

@app.get("/health")
def health_check():
    return {"status": "ok", "message": "API is running"}

@app.get("/books")
def get_all_books():
    return {"count": len(books), "books": books}

@app.get("/books/{book_title}")
def get_book(book_title: str):
    for book in books:
        if book["title"].lower() == book_title.lower():
            return book
    raise HTTPException(status_code=404, detail=f"Book '{book_title}' not found")

@app.post("/books", status_code=201)
def add_book(new_book: BookCreate):
    for book in books:
        if book["title"].lower() == new_book.title.lower():
            raise HTTPException(status_code=400, detail=f"Book '{new_book.title}' already exists")
    book_dict = new_book.model_dump()
    books.append(book_dict)
    return {"message": "Book added successfully", "book": book_dict}

@app.delete("/books/{book_title}")
def delete_book(book_title: str):
    for index, book in enumerate(books):
        if book["title"].lower() == book_title.lower():
            deleted_book = books.pop(index)
            return {"message": f"Book '{deleted_book['title']}' deleted successfully"}
    raise HTTPException(status_code=404, detail=f"Book '{book_title}' not found")

@app.put("/books/{book_title}")
def update_book(book_title: str, updated_book: BookCreate):
    for index, book in enumerate(books):
        if book["title"].lower() == book_title.lower():
            books[index] = updated_book.model_dump()
            return {"message": "Book updated successfully", "book": books[index]}
    raise HTTPException(status_code=404, detail=f"Book '{book_title}' not found")