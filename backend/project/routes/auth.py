from fastapi import APIRouter, Depends, HTTPException
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from pydantic import BaseModel
from project.database import get_db
import bcrypt

from jose import jwt
from datetime import datetime, timedelta

router = APIRouter()

#  JWT config
SECRET_KEY = "supersecretkey"
ALGORITHM = "HS256"

security = HTTPBearer()

#  Model
class LoginData(BaseModel):
    email: str
    password: str


#  REGISTER
@router.post("/register")
def register(data: LoginData):
    conn = get_db()
    cursor = conn.cursor()

    hashed_password = bcrypt.hashpw(
        data.password.encode('utf-8'),
        bcrypt.gensalt()
    )

    try:
        cursor.execute(
            "INSERT INTO users (email, password, firstName, lastName, adress, zipcode, country, phonenumber, bankaccount, role) VALUES (%s, %s, 'Test', 'User', 'straat', '1234AB', 'NL', '0612345678', 'NL00BANK12345678', 'user')",
            (data.email, hashed_password.decode('utf-8'))
        )
        conn.commit()
        return {"success": True}
    except:
        return {"success": False}
    finally:
        conn.close()


#  LOGIN + JWT
@router.post("/login")
def login(data: LoginData):
    conn = get_db()
    cursor = conn.cursor(dictionary=True)

    cursor.execute(
        "SELECT * FROM users WHERE email = %s",
        (data.email,)
    )

    user = cursor.fetchone()
    conn.close()

    if user:
        if bcrypt.checkpw(
            data.password.encode('utf-8'),
            user["password"].encode('utf-8')
        ):
            payload = {
                "sub": user["email"],
                "exp": datetime.utcnow() + timedelta(hours=2)
            }

            token = jwt.encode(payload, SECRET_KEY, algorithm=ALGORITHM)

            return {
                "success": True,
                "token": token
            }

    return {"success": False}


# TOKEN VERIFY
def verify_token(credentials: HTTPAuthorizationCredentials = Depends(security)):
    try:
        token = credentials.credentials
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        return payload
    except:
        raise HTTPException(status_code=403, detail="Invalid token")


#  PROTECTED ROUTE
@router.get("/protected")
def protected(user=Depends(verify_token)):
    return {
        "message": "Je bent ingelogd!",
        "user": user
    }
