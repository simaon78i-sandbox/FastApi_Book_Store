import mysql.connector
from models import UpdateBook,CreateBook

def get_db():
    connection = mysql.connector.connect(
        host = '127.0.0.1',
        port='3306',
        user = 'root',
        password ='kodkod',
        database='school')
    cursor = connection.cursor(dictionary=True)
    return connection,cursor

def init_db_and_table():
    connection,cursor = get_db()
    sql_quary = """
    create table if not exists books(
    id INT PRIMARY KEY AUTO_INCREMENT,
    title VARCHAR(255) not null,
    author VARCHAR(255) not null,
    price DECIMAL not null,
    stock INT not null,
    category VARCHAR(255) not null);
    """
    try:
        cursor.execute(sql_quary)
        connection.commit()
    except Exception as e:
        print(f'Error:{e}')
    else:
        print("table create successfuly")
    finally:
        connection.close()
        cursor.close()
    
def insert_default():
    quaries = ["insert into books(title,author,price,stock,category) values ('tintin','Herze',250,70000,'comedy');"
    ,"insert into books(title,author,price,stock,category) values ('lord of the ring','tolkin',250,70000,'fantasy');"
   ,"insert into books(title,author,price,stock,category) values ('mist born','brandon senderson',250,70000,'fantasy');"
   ,"insert into books(title,author,price,stock,category) values ('stormlight archive','brandon senderson',250,70000,'fantasy');"
   ,"insert into books(title,author,price,stock,category) values ('the wheele of time','robert jordan',250,70000,'fantasy');"
    ]

    connection,cursor = get_db()
    try:
        cursor.execute('select * from books;')
        if not cursor.fetchall():
            print("book added...")
            for quary in quaries:
                cursor.execute(quary)
            connection.commit()
    except Exception as e:
        print(f"Error:{e}")
    finally:
        connection.close()
        cursor.close()
        
def get_books(category:str|None):
    sql_quary = "select * from books "
    connection,cursor = get_db()
    try:
        if category:
            sql_quary+= "where category = %s;"
            cursor.execute(sql_quary,(category,))
        else:
            sql_quary+=";"
            cursor.execute(sql_quary)
        return cursor.fetchall()
    finally:
        cursor.close()
        connection.close()
        
def get_book_by_id(id:int):
    sql_quary = "select * from books where id = %s;"
    connection,cursor = get_db()
    try:
        cursor.execute(sql_quary,(id,))
        return cursor.fetchone()
    finally:
        cursor.close()
        connection.close()
        
def insert_book(details: CreateBook):
    sql_quary = "insert into books(title,author,price,stock,category) values (%s,%s,%s,%s,%s);"
    connection,cursor = get_db()
    try:
        cursor.execute(sql_quary,(details.title,details.author,details.price,details.stock,details.category))
        connection.commit()
        return get_book_by_id(cursor.lastrowid)
    finally:
        cursor.close()
        connection.close()
        
def update_book(details:UpdateBook):
    details = details.model_dump(exclude_unset=True)
    res = get_book_by_id(details["id"])
    if not res:
        return res
    sql_quary = "update books set "
    id = details["id"]
    del details["id"]
    for key in details.keys():
        sql_quary += f"{key} = %s,"
    sql_quary = sql_quary[:len(sql_quary)-1]
    sql_quary+= " where id = %s;"
    connection,cursor = get_db()
    try:
        values = tuple(details.values()) + (id,)
        cursor.execute(sql_quary,values)
        connection.commit()
        return get_book_by_id(id)
    except Exception as e:
        print(f"Error:{e}")
    finally:
        cursor.close()
        connection.close()

def delete_book(id:int):
    res = get_book_by_id(id)
    if not res:
        return res
    sql_quary = "delete from books where id = %s;"
    connection,cursor = get_db()
    try:
        cursor.execute(sql_quary,(id,))
        connection.commit()
        return id
    except Exception as e:
        print(f"Error:{e}")
    finally:
        cursor.close()
        connection.close()

def get_price_after_discount(book_id:int,discount_percent:int):
    res = get_book_by_id(book_id)
    if not res:
        return res
    price = res["price"]
    sale_price = round(price * (100 - discount_percent) / 100, 2)
    return {
        "success": True,
        "data": {
        "book_id": book_id,
        "original_price": price,
        "discount_percent": discount_percent,
        "sale_price": sale_price}
        }

def get_inventory_value():
    sql_quary = """select price,stock from books;"""
    connection,cursor = get_db()
    try:
        cursor.execute(sql_quary)
        res = cursor.fetchall()
        count = sum([dicti['stock'] for dicti in res])
        tot_price = round(sum([dicti['price']*dicti['stock'] for dicti in res]),2)
        return {"success": True,"data": {"books_count": count,"inventory_value": tot_price}}
    finally:
        connection.close()
        cursor.close()
