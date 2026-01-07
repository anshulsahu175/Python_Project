import sqlite3

DB_NAME = "Ecommerce_Database.db"

def get_connection():
    
    try:
        con = sqlite3.connect(DB_NAME)
        return con
    except sqlite3.Error as e:
        print("Database connection error:", e)
        return None


def search_item(item_name):
    
    # ItemTable : item search 
    
    try:
        con = get_connection()
        if con is None:
            return None

        cursor = con.cursor()
        query = """
        SELECT ItemId, ItemName, ItemQuantity, ItemPrice
        FROM Items
        WHERE ItemName = ?
        """
        cursor.execute(query, (item_name,))
        result = cursor.fetchone()

        con.close()
        return result

    except sqlite3.Error as e:
        print("Database query error:", e)
        return None


def update_quantity(item_id, new_qty):
    
    # Order place : quantity update 
    
    try:
        con = get_connection()
        cursor = con.cursor()

        
        query = "UPDATE Items SET ItemQuantity = ? WHERE ItemId = ?"

        cursor.execute(query, (new_qty, item_id))

        con.commit()
        con.close()

    except sqlite3.Error as e:
        print("Quantity update error:", e)
