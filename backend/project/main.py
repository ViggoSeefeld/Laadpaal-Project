from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from project.routes.auth import router as auth_router
from project.routes.users import router as users_router
from project.routes.evboxes import router as evboxes_router
from project.routes.test_data import router as test_data_router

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

app.include_router(auth_router)
app.include_router(users_router)
app.include_router(evboxes_router)
app.include_router(test_data_router)

# --- DIT BLIJFT ALTIJD ONDERAAN STAAN ---
# Alternative way to run the FastAPI backend (py main.py)
if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8000)