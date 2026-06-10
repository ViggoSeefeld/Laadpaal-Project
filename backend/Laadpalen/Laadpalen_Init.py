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


def load_laadpalen_from_database() -> dict:
    """Load laadpalen from the database EVBoxes table, indexed by serial number"""
    try:
        connection = get_db_connection()
        with connection.cursor() as cursor:
            cursor.execute("SELECT * FROM EVBoxes")
            rows = cursor.fetchall()
        
        laadpalen = {}
        for row in rows:
            # Map database fields to Laadpaal attributes
            laadpaal = Laadpaal(
                id=row['EVBOXID'],
                serial=row['serialNumber'],
                status=row['status'],
                firmwareVersion=row['softwareVersion'],
                # Add other mappings as needed
            )
            laadpalen[row['serialNumber']] = laadpaal
        
        return laadpalen
    except pymysql.Error as e:
        print(f"Error loading from database: {e}")
        return {}
    finally:
        if 'connection' in locals():
            connection.close()


def compare_and_update_laadpalen(db_laadpalen: dict, service_laadpalen: List[Laadpaal]) -> List[Laadpaal]:
    """Compare database laadpalen with service data and update where necessary"""
    merged = {}
    
    # Start with database records
    merged.update(db_laadpalen)
    
    # Compare with service data and update/add
    for service_paal in service_laadpalen:
        if service_paal.serial in merged:
            # Update existing record with service data
            db_paal = merged[service_paal.serial]
            # Update fields that may have changed
            db_paal.status = service_paal.status
            db_paal.firmwareVersion = service_paal.firmwareVersion or db_paal.firmwareVersion
            db_paal.hardwareVersion = service_paal.hardwareVersion or db_paal.hardwareVersion
            db_paal.isCharging = service_paal.isCharging
            db_paal.isLocked = service_paal.isLocked
            db_paal.chassisTemperature = service_paal.chassisTemperature
            db_paal.socketTemperature = service_paal.socketTemperature
            db_paal.ledColor = service_paal.ledColor
            db_paal.ledBrightness = service_paal.ledBrightness
            db_paal.autoStart = service_paal.autoStart
            db_paal.remoteStart = service_paal.remoteStart
            db_paal.updatedAt = service_paal.updatedAt
            print(f"Updated: {service_paal.serial}")
        else:
            # Add new record from service
            merged[service_paal.serial] = service_paal
            print(f"Added new: {service_paal.serial}")
    
    return list(merged.values())


def save_laadpalen_to_database(laadpalen: List[Laadpaal]) -> None:
    """Save laadpalen to the database EVBoxes table"""
    try:
        connection = get_db_connection()
        with connection.cursor() as cursor:
            for paal in laadpalen:
                cursor.execute("""
                    INSERT INTO EVBoxes (serialNumber, softwareVersion, status)
                    VALUES (%s, %s, %s)
                    ON DUPLICATE KEY UPDATE
                        softwareVersion = VALUES(softwareVersion),
                        status = VALUES(status)
                """, (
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
    laadpalen = compare_and_update_laadpalen(database_laadpalen, localhost_laadpalen)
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