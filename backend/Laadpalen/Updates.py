import mysql.connector

try:
    from laadpaal_service import get_chargers
except ImportError:
    from laadpaal_service import get_chargers

def run_updates():
    conn = mysql.connector.connect(
        host="localhost",
        user="root",
        password="",
        database="laadpaal"
    )
    cursor = conn.cursor(dictionary=True)

    try:
        data = get_chargers()
    except Exception as e:
        print("Failed to fetch data from laadpaal service:", e)
        return

    if not isinstance(data, list):
        print("Unexpected data format from laadpaal service")
        return

    incoming_chargers = {item['serial']: item for item in data}

    cursor.execute("SELECT * FROM Laadpalen")
    existing_rows = cursor.fetchall()
    existing_chargers = {row['serial']: row for row in existing_rows}

    for item_id, item in incoming_chargers.items():
        if item_id in existing_chargers:
            # update
            update_sql = "UPDATE Laadpalen SET " + ", ".join(f"{k}=%s" for k in item.keys() if k != 'serial') + " WHERE serial=%s"
            values = [item[k] for k in item.keys() if k != 'serial'] + [item_id]
            cursor.execute(update_sql, values)
        else:
            # insert
            insert_sql = "INSERT INTO Laadpalen (" + ", ".join(item.keys()) + ") VALUES (" + ", ".join("%s" for _ in item) + ")"
            cursor.execute(insert_sql, list(item.values()))

    conn.commit()
    cursor.close()
    conn.close()
