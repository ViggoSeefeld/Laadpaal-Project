from fastapi import APIRouter
from project.database import get_db

router = APIRouter()

@router.get("/users")
def get_users():
    conn = get_db()

    cursor = conn.cursor(dictionary=True)

    cursor.execute("SELECT * FROM users")
    users = cursor.fetchall()

    conn.close()

    return users