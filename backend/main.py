from fastapi import FastAPI
import pymysql
from fastapi.middleware.cors import CORSMiddleware


app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # or ["http://localhost:8082"]
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def read_root():
    return {"status": "De Python Backend draait!"}

def get_connection():
    return pymysql.connect(
        host="127.0.0.1",
        port=3307,
        user="root",
        password="yourpassword",  # your MySQL password
        database="evbox_manager",
        cursorclass=pymysql.cursors.DictCursor
    )

@app.get("/users")
def get_users():
    connection = get_connection()

    with connection.cursor() as cursor:
        cursor.execute("SELECT * FROM users")
        users = cursor.fetchall()

    connection.close()
    return users