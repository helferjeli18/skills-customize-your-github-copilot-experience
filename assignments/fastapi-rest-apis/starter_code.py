"""Starter code for the FastAPI REST API assignment."""

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI(title="Book Catalog API")


class BookCreate(BaseModel):
    title: str
    author: str


class Book(BookCreate):
    id: int


books = {
    1: Book(id=1, title="The Hobbit", author="J.R.R. Tolkien"),
}


@app.get("/books", response_model=list[Book])
def list_books():
    # TODO: Return all books.
    pass


@app.get("/books/{book_id}", response_model=Book)
def get_book(book_id: int):
    # TODO: Return the requested book, or raise HTTPException with status code 404.
    pass


@app.post("/books", response_model=Book, status_code=201)
def create_book(book_data: BookCreate):
    # TODO: Assign a unique ID, save the new book, and return it.
    pass


@app.put("/books/{book_id}", response_model=Book)
def update_book(book_id: int, book_data: BookCreate):
    # TODO: Replace the book details, preserving its ID, or return a 404 error.
    pass


@app.delete("/books/{book_id}")
def delete_book(book_id: int):
    # TODO: Delete the book and return a confirmation, or return a 404 error.
    pass
