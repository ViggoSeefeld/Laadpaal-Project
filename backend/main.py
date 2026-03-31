from fastapi import FastAPI, HTTPException
# Import HTTPException to show readable errors to the Client
from pydantic import BaseModel

# Use FastAPI to create a new web application instance
app = FastAPI()

class Item(BaseModel):
    text: str = None
    is_done : bool = False

items = []

# Define path.
# "/" is the root path of the application, 
# if someone visits the root URL, 
# the function `root` will be called.
@app.get("/")
def read_root():
    return {"status": "De Python Backend draait!"}

# Send curl request directly to url, pass in a item by using a query parameter (?item=apple):
# curl -Method POST "http://127.0.0.1:8000/items/?item=apple"
# curl -Method POST "http://127.0.0.1:8000/items/?item=orange"

# For example, after creating the first item 'orange', run a 'get' curl request to get the first item (which is orange).
# curl -Method GET http://127.0.0.1:8000/items/0
# Running a 'get' curl request on a item that doesnt exist will give back "Internal Server Error" (See 400-499 client errors).

# Access this endpoint by sending HTTP POST Request to this items path
@app.post("/items/")
# Instead of "str", add "Item" model (see above for class Item)
def create_item(item: Item):
    items.append(item)
    return item

# To view a specific item on the list we will use the get decorator:
# Path endpoint:
@app.get("/items/{item_id}")
def get_item(item_id: int) -> str:

    # If the index (item_id) is smaller than the length (len(items)) of the items, give back the content of item_id

    # items = ["apple", "banana", "cherry"]
        # item_id	Condition (item_id < len(items))	Result
        # 0	         0 < 3 ✅	                       "apple"
        # 2	         2 < 3 ✅	                       "cherry"
        # 3	         3 < 3 ❌	                       ❌ error (out of range)
        
    if item_id < len(items):
        return items[item_id]
    # if item doesnt exist
    else:
        raise HTTPException(status_code=404, detail=f"Item {item_id} not found")
    
@app.get("/items/")
def list_items (limit: int = 10): # max 10 indexes of items
    return items[0:limit]
# This times 10: curl -Method POST "http://127.0.0.1:8000/items/?item=apple"
# curl -Method GET "http://127.0.0.1:8000/items?limit=8": Get back 8 apples from terminal

# curl -Method GET "http://127.0.0.1:8000/items": Use the default value and return all the items you generated