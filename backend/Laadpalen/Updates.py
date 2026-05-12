import requests
from backend.Laadpalen import Laadpaal

def run_updates():
    response = requests.get('http://localhost:5000/api/chargers')
    if response.status_code != 200:
        print("Failed to fetch data")
        return

    data = response.json()
    incoming_chargers = {item['serial']: item for item in data}
    existing_chargers = {Laadpaal.serial: laadpaal for laadpaal in Laadpaal.query.all()}

    # Check all current instances first and update only when values changed
    for charger_id, charger in existing_chargers.items():
        item = incoming_chargers.get(charger_id)
        if not item:
            continue

        changed = False
        for key, value in item.items():
            if hasattr(charger, key):
                current_value = getattr(charger, key)
                if current_value != value:
                    setattr(charger, key, value)
                    changed = True
        if changed:
            db.session.add(charger)

    for item_id, item in incoming_chargers.items():
        if item_id not in existing_chargers:
            new_charger = Charger(**item)
            db.session.add(new_charger)

    db.session.commit()
