from fastapi import FastAPI

# Use FastAPI to create a new web application instance
app = FastAPI()

# Define path.
# "/" is the root path of the application, 
# if someone visits the root URL, 
# the function `root` will be called.
@app.get("/")
def read_root():
    return {"status": "De Python Backend draait!"}