# 📘 Assignment: Building REST APIs with FastAPI

## 🎯 Objective

Build a small book-catalog REST API with FastAPI to practice HTTP methods, request validation, and handling missing resources.

## 📝 Tasks

### 🛠️ Set Up the API and Read Books

#### Description
Complete the starter code to define the API and let clients retrieve books from the in-memory collection.

#### Requirements
Completed program should:

- Install dependencies with `python -m pip install -r requirements.txt` and start the server with `uvicorn starter_code:app --reload`.
- Define the provided Pydantic models and use the in-memory book collection; no database is needed.
- Return all books from `GET /books` and one book from `GET /books/{book_id}`.
- Return a `404` response when a requested book does not exist.
- Allow the routes to be tested through FastAPI's interactive `/docs` page.


### 🛠️ Create and Update Books

#### Description
Add endpoints that accept book details and create new books or replace the details of an existing book.

#### Requirements
Completed program should:

- Create a book with `POST /books`, assign it a unique ID, and return a `201` status code.
- Use the `BookCreate` model to validate the required `title` and `author` fields.
- Update a book with `PUT /books/{book_id}` while keeping its ID unchanged.
- Return `404` when a `PUT` request targets a book that does not exist.


### 🛠️ Delete Books

#### Description
Allow clients to remove a book from the collection and report missing books clearly.

#### Requirements
Completed program should:

- Delete a book with `DELETE /books/{book_id}` and return a confirmation message.
- Return `404` when a `DELETE` request targets a book that does not exist.
- Keep all changes in memory; the collection may reset when the server restarts.
