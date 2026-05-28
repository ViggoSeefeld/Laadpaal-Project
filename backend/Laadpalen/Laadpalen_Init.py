import json
import os
from pathlib import Path
from typing import List

import pymysql
import requests
from Laadpaal import Laadpaal


def get_db_connection():
    return pymysql.connect(
        host=os.getenv('DB_HOST', 'localhost'),
        user=os.getenv('DB_USER', 'root'),
        password=os.getenv('DB_PASSWORD', 'password'),
        database=os.getenv('DB_NAME', 'evbox_manager'),
        port=int(os.getenv('DB_PORT', 3306)),
        cursorclass=pymysql.cursors.DictCursor
    )


def fetch_laadpalen() -> List[Laadpaal]:
    """Fetch laadpaal data from localhost:5000 and create instances"""
    try:
        response = requests.get('http://localhost:5000/api/chargers')
        response.raise_for_status()
        data = response.json()
        laadpalen = []
        
        # Handle both direct array and wrapped response with 'results' key
        items = data.get('results', data) if isinstance(data, dict) else data
        items = items if isinstance(items, list) else [items]
        
        # items = data['results']
        
        for item in items:
            laadpaal = Laadpaal.from_dict(item)
            laadpalen.append(laadpaal)
        
        return laadpalen
    
    except requests.exceptions.RequestException as e:
        print(f"Error fetching data: {e}")
        return []


def load_laadpalen_from_database() -> List[Laadpaal]:
    """Load laadpalen from the database EVBoxes table"""
    try:
        connection = get_db_connection()
        with connection.cursor() as cursor:
            cursor.execute("SELECT * FROM EVBoxes")
            rows = cursor.fetchall()
        
        laadpalen = []
        for row in rows:
            # Map database fields to Laadpaal attributes
            laadpaal = Laadpaal(
                id=row['EVBOXID'],
                serial=row['serialNumber'],
                status=row['status'],
                firmwareVersion=row['softwareVersion'],
                # Add other mappings as needed
            )
            laadpalen.append(laadpaal)
        
        return laadpalen
    except pymysql.Error as e:
        print(f"Error loading from database: {e}")
        return []
    finally:
        if 'connection' in locals():
            connection.close()


def merge_laadpalen(existing: List[Laadpaal], fetched: List[Laadpaal]) -> List[Laadpaal]:
    unique_records = {}
    for paal in existing + fetched:
        unique_records[paal.serial] = paal
    return list(unique_records.values())


def save_laadpalen_to_database(laadpalen: List[Laadpaal]) -> None:
    """Save laadpalen to the database EVBoxes table"""
    try:
        connection = get_db_connection()
        with connection.cursor() as cursor:
            # Clear existing data (optional, or use UPSERT)
            cursor.execute("DELETE FROM EVBoxes")
            
            for paal in laadpalen:
                cursor.execute("""
                    INSERT INTO EVBoxes (locationID, serialNumber, softwareVersion, status)
                    VALUES (%s, %s, %s, %s)
                    ON DUPLICATE KEY UPDATE
                        softwareVersion = VALUES(softwareVersion),
                        status = VALUES(status)
                """, (
                    1,  # Default locationID, adjust as needed
                    paal.serial,
                    paal.firmwareVersion or paal.hardwareVersion or 'Unknown',
                    paal.status
                ))
        
        connection.commit()
        print(f"Saved {len(laadpalen)} Laadpaal instances to database")
    except pymysql.Error as e:
        print(f"Error saving to database: {e}")
    finally:
        if 'connection' in locals():
            connection.close()


if __name__ == "__main__":
    database_laadpalen = load_laadpalen_from_database()
    localhost_laadpalen = fetch_laadpalen()
    laadpalen = merge_laadpalen(database_laadpalen, localhost_laadpalen)
    save_laadpalen_to_database(laadpalen)
    for paal in laadpalen:
        print(f"\n=== Laadpaal {paal.serial} ===")
        print(f"ID: {paal.id}, Name: {paal.name}, Location: {paal.location}")
        print(f"Status: {paal.status}, IsCharging: {paal.isCharging}, IsLocked: {paal.isLocked}")
        print(f"Hardware: v{paal.hardwareVersion}, Firmware: v{paal.firmwareVersion}")
        print(f"Temperature - Chassis: {paal.chassisTemperature}°C, Socket: {paal.socketTemperature}°C")
        print(f"LED: {paal.ledColor} @ {paal.ledBrightness}% brightness")
        print(f"AutoStart: {paal.autoStart}, RemoteStart: {paal.remoteStart}")
        print(f"Created: {paal.createdAt}, Updated: {paal.updatedAt}")