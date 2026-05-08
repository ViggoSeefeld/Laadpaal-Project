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
        
        for item in items:
            laadpaal = Laadpaal.from_dict(item)
            laadpalen.append(laadpaal)
        
        return laadpalen
    except requests.exceptions.RequestException as e:
        print(f"Error fetching data: {e}")
        return []


def save_laadpalen_to_database(laadpalen: List[Laadpaal], filename: str = 'laadpalen.json') -> None:
    database_dir = Path(__file__).resolve().parents[2] / 'database'
    database_dir.mkdir(parents=True, exist_ok=True)
    output_file = database_dir / filename

    existing_records = []
    if output_file.exists():
        try:
            with output_file.open('r', encoding='utf-8') as f:
                existing_records = json.load(f)
        except (json.JSONDecodeError, OSError) as e:
            print(f"Warning: could not read existing database file: {e}")
            existing_records = []

    all_records = existing_records + [paal.to_dict() for paal in laadpalen]
    unique_records = {}

    def record_key(record: dict):
        if record.get('id') is not None:
            return f"id:{record['id']}"
        if record.get('serial'):
            return f"serial:{record['serial']}"
        return json.dumps(record, sort_keys=True)

    for record in all_records:
        unique_records[record_key(record)] = record

    deduped_records = list(unique_records.values())
    with output_file.open('w', encoding='utf-8') as f:
        json.dump(deduped_records, f, ensure_ascii=False, indent=2)

    print(f"Saved {len(deduped_records)} unique Laadpaal instances to {output_file}")


if __name__ == "__main__":
    laadpalen = fetch_laadpalen()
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