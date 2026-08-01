from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel

book = {
    "title": "Dế Mèn Phiêu Lưu Ký",
    "author": "Tô Hoài",
    "price": 45000,
    "pages": 200,
}


# Bải 1
class BookCreate(BaseModel):
    title: str
    author: str
    price: int
    pages: int


class BookResponse(BookCreate):
    id: int


# Bài 2
books_db = []
book_id_counter = 1

app = FastAPI()


@app.post("/books", response_model=BookResponse)
def create_book(book_new: BookCreate):
    global book_id_counter
    new_book = {"id": book_id_counter, **book_new.model_dump()}
    books_db.append(new_book)
    book_id_counter += 1
    return new_book


@app.get("/books/{id}", response_model=BookResponse)
def get_by_id(id: int):
    find_id = next((item for item in books_db if item["id"] == id), None)
    if not find_id:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Không tìm thấy id tương ứng"
        )
    return find_id
