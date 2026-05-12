import requests
from laadpaal import db, Charger

def run_updates():
    response = requests.get('http://localhost:5000/api/chargers')
    if response.status_code == 200:
        data = response.json()
        for item in data:
            charger = Charger.query.filter_by(id=item['id']).first()
            if charger:
                for key, value in item.items():
                    if hasattr(charger, key):
                        setattr(charger, key, value)
            else:
                new_charger = Charger(**item)
                db.session.add(new_charger)
        db.session.commit()
    else:
        print("Failed to fetch data")
