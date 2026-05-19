from fastapi import APIRouter

router = APIRouter()

# --- HIER VOEG JE DE DATA ROUTES TOE ---

@router.get("/get_users")
def get_users():
    return [
        {"id": 1, "name": "Roland Admin", "email": "roland@example.com", "phone": "0612345678", "pass": "PAS123", "status": "Actief"},
        {"id": 2, "name": "Test Gebruiker", "email": "test@weerstand.nl", "phone": "0687654321", "pass": "PAS999", "status": "Inactief"}
    ]

@router.get("/get_sessions")
def get_sessions():
    return [
        {"id": 1, "datum": "2024-05-20", "tijd": "14:30", "verbruik": "12.5 kWh", "kosten": "€4,50"},
        {"id": 2, "datum": "2024-05-21", "tijd": "09:15", "verbruik": "8.2 kWh", "kosten": "€2,95"}
    ]

@router.get("/get_chargers")
def get_chargers():
    return [
        {"id": 1, "locatie": "Parkeerplaats Noord", "status": "Online", "vermogen": "22kW"},
        {"id": 2, "locatie": "Ingang Zuid", "status": "Offline", "vermogen": "11kW"}
    ]

@router.get("/get_locations")
def get_locations():
    return [
        {"id": 1, "naam": "Hoofdkantoor", "adres": "Stationsplein 1", "stad": "Utrecht"},
        {"id": 2, "naam": "Magazijn", "adres": "Industrieweg 45", "stad": "Amersfoort"}
    ]