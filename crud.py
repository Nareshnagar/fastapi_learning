from fastapi import FastAPI,status
from fastapi.exceptions import HTTPException
from pydantic import BaseModel

books=[
    {
        "id": 1,
        "title": "The Great Gatsby",
        "author": "F. Scott Fitzgerald",
        "year": 1925
    },{
        "id": 2,
        "title": "To Kill a Mockingbird",
        "author": "Harper Lee",
        "year": 1960
    },{
        "id": 3,
        "title": "1984",
        "author": "George Orwell",
        "year": 1948
    },{
        "id": 4,
        "title": "The Catcher in the Rye",
        "author": "J.D. Salinger",
        "year": 1951
    }
]


app = FastAPI()

@app.get("/book")
def get_books():
    return books

@app.get("/book/{book_id}")
def get_book(book_id: int):
    for book in books:
        if book["id"] == book_id:
            return book
        
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Book not found") 

class Book(BaseModel):
    id: int
    title: str
    author: str
    year: int

@app.post("/book")
def create_book(book: Book):
    new_book = book.model_dump()
    books.append(new_book)
    return new_book

class UpdateBook(BaseModel):
    id: int
    title: str
    author: str
    year: int

@app.put("/book/{book_id}")
def update_book(book_id: int, book_update: UpdateBook):
    for book in books:
        if book['id'] == book_id:
            book['title']= book_update.title
            book['author']= book_update.author
            book['year']= book_update.year
            return book
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Book not found")  

@app.delete("/book/{book_id}")
def delete_book(book_id: int):
    for book in books:
        if book["id"] == book_id:
            books.remove(book)
            return {"message": "book deleted successfully"}

    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Book not found")