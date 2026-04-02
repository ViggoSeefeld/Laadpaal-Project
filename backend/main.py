from fastapi import FastAPI, HTTPException
# Import HTTPException to show readable errors to the Client
from pydantic import BaseModel

# Use FastAPI to create a new web application instance
app = FastAPI()

# if someone visits the root URL, he function `read_root` will be called.
@app.get("/")
def read_root():
    return {"status": "De Python Backend draait!"}

# -------------------------------
# Testing FastApi Api Requests:
# -------------------------------

# Post method: send data to the server, typically for creating new resources
@app.post("/items/")
def create_item(name: str, price: float):
    return {"name": name, "price": price} # returns item in JSON response

# Put method: update an existing resource
@app.put("/items/{item_id}") # Add {item_id} as a path parameter to specify which item we want to update
def update_item(item_id: int, name: str, price: float):
    return {"item_id": item_id, "name": name, "price": price} # returns item in JSON response

# Delete method: remove a item from our list
@app.delete("/items/{item_id}")
def delete_item(item_id: int): # Deletes specified item_id
    return {"message": f"Item {item_id} deleted successfully"}
