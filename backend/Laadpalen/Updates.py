import requests
import mysql.connector

def run_updates():
    conn = mysql.connector.connect(
        host="localhost",
        user="root",
        password="",
        database="laadpaal"
    )
    cursor = conn.cursor(dictionary=True)

    response = requests.get('http://localhost:5000/api/chargers')
    if response.status_code != 200:
        print("Failed to fetch data")
        return

    data = response.json()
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
