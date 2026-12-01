import sqlite3
mydb = sqlite3.connect("Shop.db")
mycursor = mydb.cursor()
#customer
def create_customer(name , phone , photo ):
    sql = "INSERT INTO Customers (name , phone , photo) VALUES (?, ? ,?)"
    val = (name , phone , photo)
    mycursor.execute(sql, val)
    mydb.commit()
    return mycursor.lastrowid    

def read_all_customers():
    sql="SELECT * FROM Customers"
    mycursor.execute(sql)
    data = mycursor.fetchall()
    return data

#factors
def create_factor(cid , date , total ):
    sql = "INSERT INTO Factors (cid , date , total) VALUES (?, ? ,?)"
    val = (cid , date , total)
    mycursor.execute(sql, val)
    mydb.commit()
    return mycursor.lastrowid  

def update_factor(fid , total):
    sql = "UPDATE Factors SET total = ? WHERE id = ?"
    val = (total, fid)
    mycursor.execute(sql, val)
    mydb.commit()

#factor-details
def create_factor_details(fid, pid , no, price , total):
    sql = "INSERT INTO Factor_Details (fid, pid , no, price , total) VALUES (?, ? ,? , ? ,?)"
    val = (fid, pid , no, price , total)
    mycursor.execute(sql, val)
    mydb.commit()
    return mycursor.lastrowid  
    
def create_factor_all_details(myList):
    sql = "INSERT INTO Factor_Details (fid, pid , no, price , total) VALUES (?, ? ,? , ? ,?)"
    mycursor.executemany(sql, myList)
    mydb.commit()
    return mycursor.lastrowid      

def delete_factor_details(fid):
    sql = "DELETE FROM Factor_Details WHERE fid = ?"
    val = (fid , )
    mycursor.execute(sql, val)
    mydb.commit()
    


#product
def create_product(name , price):
    sql = "INSERT INTO Products (name, price) VALUES (?, ?)"
    val = (name , price)
    mycursor.execute(sql, val)
    mydb.commit()
    return mycursor.lastrowid

def create_products(myList):
    sql = "INSERT INTO Products (name, price) VALUES (?, ?)"
    val = myList
    mycursor.executemany(sql, val)
    mydb.commit()
    return mycursor.lastrowid

def read_all_products():
    sql="SELECT * FROM Products ORDER BY name "
    mycursor.execute(sql)
    data = mycursor.fetchall()
    return data

def read_products_between(id1 , id2):
    sql="SELECT * FROM Products WHERE id BETWEEN ? AND ?"
    val=(id1 , id2)
    mycursor.execute(sql,val)
    data = mycursor.fetchall()
    return data

def read_product_by_id(id):
    sql="SELECT * FROM Products WHERE id = ?"
    val=(id , )
    mycursor.execute(sql, val)
    data = mycursor.fetchone()
    return data

def read_products_by_name(name):
    sql="SELECT * FROM Products WHERE name LIKE ?"
    val=(f'%{name}%' , )
    mycursor.execute(sql, val)
    data = mycursor.fetchall()
    return data

def read_product_by_name(name):
    sql="SELECT id FROM Products WHERE name = ?"
    val=(name , )
    mycursor.execute(sql, val)
    data = mycursor.fetchone()
    if data:
        return data[0]
    return None

def del_from_product_by_id(id):
    sql = 'DELETE FROM  Products WHERE id = ?'
    val = (id , )
    mycursor.execute(sql , val)
    mydb.commit()

def update_product(id, price):
    sql = 'UPDATE Products SET price = ? WHERE id = ?'
    val = (price , id)
    mycursor.execute(sql , val)
    mydb.commit()

if __name__ == '__main__':
    print( read_all_products())

