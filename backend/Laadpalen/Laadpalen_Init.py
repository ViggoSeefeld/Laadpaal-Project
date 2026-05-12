import json
from pathlib import Path

import requests
from typing import List
from Laadpaal import Laadpaal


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


def load_laadpalen_from_database(filename: str = 'laadpalen.json') -> List[Laadpaal]:
    database_dir = Path(__file__).resolve().parents[2] / 'database'
    output_file = database_dir / filename
    if not output_file.exists():
        return []

    try:
        with output_file.open('r', encoding='utf-8') as f:
            records = json.load(f)
    except (json.JSONDecodeError, OSError) as e:
        print(f"Warning: could not read existing database file: {e}")
        return []

    laadpalen = []
    for record in records:
        if isinstance(record, dict):
            laadpalen.append(Laadpaal.from_dict(record))
    return laadpalen


def merge_laadpalen(existing: List[Laadpaal], fetched: List[Laadpaal]) -> List[Laadpaal]:
    unique_records = {}
    for paal in existing + fetched:
        unique_records[paal.serial] = paal
    return list(unique_records.values())


def save_laadpalen_to_database(laadpalen: List[Laadpaal], filename: str = 'laadpalen.json') -> None:
    database_dir = Path(__file__).resolve().parents[2] / 'database'
    database_dir.mkdir(parents=True, exist_ok=True)
    output_file = database_dir / filename

    with output_file.open('w', encoding='utf-8') as f:
        json.dump([paal.to_dict() for paal in laadpalen], f, ensure_ascii=False, indent=2)

    print(f"Saved {len(laadpalen)} unique Laadpaal instances to {output_file}")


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