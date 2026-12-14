import data
from fastapi import FastAPI,status,HTTPException,Path,Query,Request
from models import CreateBook,UpdateBook
import time

data.init_db_and_table()
data.insert_default()
app = FastAPI(title="FastApi Book Store")

@app.middleware("http")
async def my_middleware(request: Request, call_next):
    start = time.time()
    response = await call_next(request)  
    ms = round((time.time() - start) * 1000, 1)
    print(request.method + " " + request.url.path + " -> "+ str(response.status_code) + " (" + str(ms) + " ms)")
    return response   

@app.get('/books',status_code=status.HTTP_200_OK)
def get_books(category :str|None = None):
    res = None
    try:
        res = data.get_books(category)
    except Exception as e:
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,detail= \
            {"success": False, "message": "Inrternal server error"})
    if not res:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail= \
            {"success": False, "message": "Books not found"})
    return {"success": True, "data": res}

@app.get('/books/{book_id}/sale-price',status_code=status.HTTP_200_OK)
def get_price_after_discount(book_id:int=Path(gt=0),discount_percent:int = Query(ge=0,le=100)):
    res = None
    try:
        res = data.get_price_after_discount(book_id,discount_percent)
    except Exception as e:
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,detail= \
            {"success": False, "message": "Internal server error"})
    if not res:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=\
            {"success": False, "message": "Books not found"})
    return res

@app.get('/stats/inventory-value',status_code=status.HTTP_200_OK)
def get_inventory_value():
    try:
        return data.get_inventory_value()
    except Exception as e:
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,detail= \
            {"success": False, "message": "Internal server error"})
     
@app.get('/books/{book_id}',status_code=status.HTTP_200_OK)
def find_book_by_id(id:int = Query(gt=0)):
    res = None
    try:
        res = data.get_book_by_id(id)
    except Exception as e:
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,detail= \
            {"success": False, "message": "Inrternal server error"})
    if not res:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail= \
            {"success": False, "message": "Book not found"})
    return {"success": True, "data": res}

@app.post('/books',status_code=status.HTTP_201_CREATED)
def insert_book(details : CreateBook):
    res = None
    try:
        res = data.insert_book(details)
    except Exception as e:
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,detail= \
            {"success": False, "message": "Inrternal server error"})
    if not res:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST,detail={"success": False, "message": "Bad request"})
    return {"success": True, "data": res}

@app.put('/books/{book_id}',status_code=status.HTTP_200_OK)
def update_book(details :UpdateBook):
    res = None
    try:
        res = data.update_book(details)
    except Exception as e:
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,detail= \
            {"success": False, "message": "Inrternal server error"})
    if not res:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=\
            {"success": False, "message": "Book not found"})
    return {"success": True, "data": res}

@app.delete('/books/{book_id}',status_code=status.HTTP_200_OK)
def delete_book(id:int = Query(gt=0)):
    res = None
    try:
        res = data.delete_book(id)
    except Exception as e:
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,detail= \
            {"success": False, "message": "Inrternal server error"})
    if not res:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=\
            {"success": False, "message": "Book not found"})
    return {"success": True,"data": {"deleted_id": id}}
