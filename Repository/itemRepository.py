from Util.itemConnection import connection


def insert(item_dto):
    conn = connection()
    cursor = conn.cursor()

    query = """
        INSERT INTO items (item_code, name, description, qty, price)
        VALUES (%s, %s, %s, %s, %s)
    """
    values = (
        item_dto.code,
        item_dto.name,
        item_dto.description,
        item_dto.qty,
        item_dto.price
    )

    cursor.execute(query, values)
    conn.commit()
    cursor.close()
    conn.close()


def find_by_code(item_code):
    conn = connection()
    cursor = conn.cursor(dictionary=True)

    query = "SELECT * FROM items WHERE item_code = %s"
    cursor.execute(query, (item_code,))
    data = cursor.fetchone()

    cursor.close()
    conn.close()
    return data


def update(stock):
    conn = connection()
    cursor = conn.cursor()

    query = """
        UPDATE items
        SET name = %s,
            description = %s,
            qty = %s,
            price = %s
        WHERE item_code = %s
    """
    values = (
        stock.name,
        stock.description,
        stock.qty,
        stock.price,
        stock.code
    )

    cursor.execute(query, values)
    conn.commit()
    cursor.close()
    conn.close()


def get_all():
    conn = connection()
    cursor = conn.cursor()

    query = "SELECT * FROM items"
    cursor.execute(query)
    data = cursor.fetchall()

    cursor.close()
    conn.close()
    return data


def delete(item_code):
    conn = connection()
    cursor = conn.cursor()

    query = "DELETE FROM items WHERE item_code = %s"
    cursor.execute(query, (item_code,))
    conn.commit()

    rows_affected = cursor.rowcount
    cursor.close()
    conn.close()
    return rows_affected


def update_quantity(item_code, new_qty):
    conn = connection()
    cursor = conn.cursor()

    query = "UPDATE items SET qty = %s WHERE item_code = %s"
    cursor.execute(query, (new_qty, item_code))
    conn.commit()

    cursor.close()
    conn.close()