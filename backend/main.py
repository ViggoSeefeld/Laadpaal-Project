from fastapi import FastAPI

# Use FastAPI to create a new web application instance
app = FastAPI()

# Define path.
# "/" is the root path of the application, 
# if someone visits the root URL, 
# the function `root` will be called.
@app.get("/")
def root():
    return {"message": "Hello World"}