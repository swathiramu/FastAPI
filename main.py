from fastapi import FastAPI 
app = FastAPI()
#/books/default
#/books/{book_name}
@app.get("/books/default")
async def books():
    return "Python programming"


@app.get("/books/{book_name}")
async def hello(book_name): 
    return book_name