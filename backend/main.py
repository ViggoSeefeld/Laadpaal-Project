from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

# CORS instellingen (De beveiliging)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def read_root():
    return {"status": "De Python Backend draait!"}

# --- HIER VOEG JE DE DATA ROUTES TOE ---

@app.get("/get_users")
def get_users():
    return [
        {"id": 1, "name": "Roland Admin", "email": "roland@example.com", "phone": "0612345678", "pass": "PAS123", "status": "Actief"},
        {"id": 2, "name": "Test Gebruiker", "email": "test@weerstand.nl", "phone": "0687654321", "pass": "PAS999", "status": "Inactief"}
    ]

@app.get("/get_sessions")
def get_sessions():
    return [
        {"id": 1, "datum": "2024-05-20", "tijd": "14:30", "verbruik": "12.5 kWh", "kosten": "€4,50"},
        {"id": 2, "datum": "2024-05-21", "tijd": "09:15", "verbruik": "8.2 kWh", "kosten": "€2,95"}
    ]

@app.get("/get_chargers")
def get_chargers():
    return [
        {"id": 1, "locatie": "Parkeerplaats Noord", "status": "Online", "vermogen": "22kW"},
        {"id": 2, "locatie": "Ingang Zuid", "status": "Offline", "vermogen": "11kW"}
    ]

@app.get("/get_locations")
def get_locations():
    return [
        {"id": 1, "naam": "Hoofdkantoor", "adres": "Stationsplein 1", "stad": "Utrecht"},
        {"id": 2, "naam": "Magazijn", "adres": "Industrieweg 45", "stad": "Amersfoort"}
    ]

# --- DIT BLIJFT ALTIJD ONDERAAN STAAN ---
if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8080)