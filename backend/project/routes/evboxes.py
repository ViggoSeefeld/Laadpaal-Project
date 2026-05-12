from fastapi import APIRouter
from project.database import get_db

router = APIRouter()

@router.get("/evboxes")
def get_evboxes():
    conn = get_db()

    cursor = conn.cursor(dictionary=True)

    cursor.execute("""
        SELECT 
            evboxes.EVBOXID,
            EVBOXLocations.locationName,
            evboxes.status,
            chargeSessions.sessionEnd

        FROM evboxes

        LEFT JOIN chargeSessions
            ON evboxes.EVBOXID = chargeSessions.EVBOXID

        LEFT JOIN EVBOXLocations
            ON evboxes.locationID = EVBOXLocations.locationID
    """)

    evboxes = cursor.fetchall()

    conn.close()

    return evboxes