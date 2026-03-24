from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def read_root():
    return {"status": "De Python Backend draait!"}