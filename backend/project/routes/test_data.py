from fastapi import APIRouter

router = APIRouter()

@router.get("/get_users")
def get_users():
    return [
        {"id": 1, "name": "Roland Admin", "email": "roland@example.com", "phone": "0612345678", "pass": "PAS123", "status": "Actief"},
        {"id": 2, "name": "Test Gebruiker", "email": "test@weerstand.nl", "phone": "0687654321", "pass": "PAS999", "status": "Inactief"}
    ]

@router.get("/get_chargers")
def get_chargers():
    return [
        {
            "id": 1, 
            "name": "Paal 01 - Snellader", 
            "location": "Parkeerplaats Noord", 
            "status": "on", 
            "power": "50kW", 
            "price": "€0,65/kWh", 
            "usage": "340 kWh"
        },
        {
            "id": 2, 
            "name": "Paal 02 - Normaal", 
            "location": "Ingang Zuid", 
            "status": "off", 
            "power": "11kW", 
            "price": "€0,35/kWh", 
            "usage": "0 kWh"
        },
        {
            "id": 3, 
            "name": "Paal 03 - Normaal", 
            "location": "Bezoekers", 
            "status": "ond", 
            "power": "22kW", 
            "price": "€0,35/kWh", 
            "usage": "120 kWh"
        }
    ]

@router.get("/get_sessions")
def get_sessions():
    return [
        {
            "id": 1, 
            "charger": "Paal 01 - Snellader", 
            "location": "Parkeerplaats Noord", 
            "user": "Roland Admin", 
            "start": "2024-05-20 14:30", 
            "end": "2024-05-20 15:45", 
            "kwh": "12.5", 
            "status": "Voltooid"
        },
        {
            "id": 2, 
            "charger": "Paal 02 - Normaal", 
            "location": "Ingang Zuid", 
            "user": "Test Gebruiker", 
            "start": "2024-05-21 09:15", 
            "end": "2024-05-21 11:30", 
            "kwh": "8.2", 
            "status": "Actief"
        }
    ]

@router.get("/get_locations")
def get_locations():
    return [
        {
            "id": 1, 
            "name": "Hoofdkantoor", 
            "address": "Stationsplein 1", 
            "city": "Utrecht"
        },
        {
            "id": 2, 
            "name": "Magazijn", 
            "address": "Industrieweg 45", 
            "city": "Amersfoort"
        }
    ]