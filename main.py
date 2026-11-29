from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from pydantic import BaseModel, Field
from database import Book, get_db

app = FastAPI(
    title="Personal Library API",
    description="API for managing a personal library"
)

class BookModel(BaseModel):
    title: str
    author: str
    year: int = Field(..., ge=1800, le=2025)


@app.post("/books/")
def create_book(book: BookModel, db: Session = Depends(get_db)):
    db_book = Book(
        title=book.title,
        author=book.author,
        year=book.year
    )
    db.add(db_book)
    db.commit()
    db.refresh(db_book)
    return db_book


@app.get("/books/")
def get_books(skip: int = 0, limit: int = 100,
              db: Session = Depends(get_db)):
    return db.query(Book).order_by(Book.id).offset(skip).limit(limit).all()


@app.get("/books/author/{author}")
def search_author(author: str, db: Session = Depends(get_db)):
    return db.query(Book).filter(
        Book.author.ilike(f"%{author}%")
    ).all()


@app.get("/books/year/{start_year}/{end_year}")
def filter_year(start_year: int, end_year: int,
                db: Session = Depends(get_db)):
    return db.query(Book).filter(
        Book.year.between(start_year, end_year)
    ).all()


@app.get("/books/{book_id}")
def get_book(book_id: int, db: Session = Depends(get_db)):
    book = db.query(Book).filter(Book.id == book_id).first()

    if not book:
        raise HTTPException(status_code=404, detail="Book not found")

    return book


@app.put("/books/{book_id}")
def update_book(book_id: int, book: BookModel,
                db: Session = Depends(get_db)):
    db_book = db.query(Book).filter(Book.id == book_id).first()

    if not db_book:
        raise HTTPException(status_code=404, detail="Book not found")

    db_book.title = book.title
    db_book.author = book.author
    db_book.year = book.year

    db.commit()
    db.refresh(db_book)
    return db_book


@app.delete("/books/{book_id}")
def delete_book(book_id: int, db: Session = Depends(get_db)):
    db_book = db.query(Book).filter(Book.id == book_id).first()

    if not db_book:
        raise HTTPException(status_code=404, detail="Book not found")

    db.delete(db_book)
    db.commit()

    return {"message": "Book deleted"}