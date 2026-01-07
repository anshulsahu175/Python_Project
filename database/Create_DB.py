import sqlite3

# Database name
DB_NAME = "Ecommerce_Database.db"

try:
    # Step 1: Connect to database
    con = sqlite3.connect(DB_NAME)
    cursor = con.cursor()

    # Step 2: Create table
    create_table_query = """
    CREATE TABLE IF NOT EXISTS Items (
        ItemId INTEGER PRIMARY KEY,
        ItemName TEXT NOT NULL,
        ItemPrice INTEGER NOT NULL,
        ItemQuantity INTEGER NOT NULL
    )
    """
    cursor.execute(create_table_query)

    # Step 3: Insert data (50 items)
    items_data = [
        (1, "Mobile Phone", 8999, 50),
        (2, "Laptop Bag", 2499, 40),
        (3, "Wireless Mouse", 799, 100),
        (4, "Keyboard", 1299, 80),
        (5, "Bluetooth Speaker", 3499, 60),
        (6, "Headphones", 1999, 70),
        (7, "Power Bank", 1599, 90),
        (8, "USB Cable", 299, 200),
        (9, "Smart Watch", 6999, 30),
        (10, "Tablet", 9999, 25),

        (11, "Charger Adapter", 999, 150),
        (12, "Laptop Stand", 1899, 45),
        (13, "Webcam", 2599, 35),
        (14, "Microphone", 4999, 20),
        (15, "Router", 3499, 40),
        (16, "SSD 256GB", 4599, 50),
        (17, "Hard Disk 1TB", 5999, 30),
        (18, "Pendrive 64GB", 899, 120),
        (19, "Pendrive 128GB", 1499, 90),
        (20, "Graphics Tablet", 7999, 15),

        (21, "Monitor 24inch", 9999, 20),
        (22, "HDMI Cable", 499, 180),
        (23, "Extension Board", 699, 100),
        (24, "WiFi Dongle", 1299, 60),
        (25, "Printer", 8999, 10),
        (26, "Scanner", 7499, 8),
        (27, "UPS", 6499, 12),
        (28, "Cooling Pad", 1599, 55),
        (29, "Laptop Sleeve", 1199, 65),
        (30, "Desk Lamp", 899, 75),

        (31, "Smart Bulb", 1299, 85),
        (32, "Earbuds", 2999, 40),
        (33, "Fitness Band", 3999, 25),
        (34, "Game Controller", 2499, 30),
        (35, "VR Headset", 8999, 10),
        (36, "Projector", 9999, 5),
        (37, "Soundbar", 7999, 18),
        (38, "Digital Camera", 9999, 7),
        (39, "Tripod Stand", 1499, 50),
        (40, "Memory Card 128GB", 1799, 70),

        (41, "Memory Card 256GB", 2999, 45),
        (42, "Laptop Cleaning Kit", 499, 150),
        (43, "Screen Protector", 299, 200),
        (44, "Phone Cover", 399, 180),
        (45, "Tablet Cover", 799, 90),
        (46, "Stylus Pen", 999, 60),
        (47, "Barcode Scanner", 6999, 15),
        (48, "POS Machine", 9999, 6),
        (49, "Smart Plug", 1499, 70),
        (50, "Wireless Charger", 2499, 35)
    ]

    insert_query = """
    INSERT OR IGNORE INTO Items
    (ItemId, ItemName, ItemPrice, ItemQuantity)
    VALUES (?, ?, ?, ?)
    """

    cursor.executemany(insert_query, items_data)

    # Step 4: Commit changes
    con.commit()

    print("Table created and 50 items inserted successfully.")

except sqlite3.Error as e:
    print("Database error:", e)

finally:
    if con:
        con.close()
