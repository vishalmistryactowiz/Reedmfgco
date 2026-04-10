import mysql.connector
import json

CATEGORY_TABLE = "category"

def make_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="actowiz",
        database="reed",
        autocommit=False,
    )

def create_table_category():
    conn = make_connection()
    cursor = conn.cursor()

    query = f"""
    CREATE TABLE IF NOT EXISTS {CATEGORY_TABLE} (
        id INT AUTO_INCREMENT PRIMARY KEY,
        product_name VARCHAR(255),
        product_image LONGTEXT,
        product_features LONGTEXT,
        items LONGTEXT
    )
    """
    cursor.execute(query)
    conn.commit()
    cursor.close()
    conn.close()

def insert_into_category(data):
    conn = make_connection()
    cursor = conn.cursor()
    query = f"""
    INSERT INTO {CATEGORY_TABLE} (
        product_name,
        product_image,
        product_features,
        items
    ) VALUES (%s, %s, %s, %s)
    """
    values = (
        data.get("product_name", ""),
        json.dumps(data.get("product_image", []), ensure_ascii=False),
        json.dumps(data.get("product_features", []), ensure_ascii=False),
        json.dumps(data.get("items", []), ensure_ascii=False),
    )
    cursor.execute(query, values)
    conn.commit()
    cursor.close()
    conn.close()