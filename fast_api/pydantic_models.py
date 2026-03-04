from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

items = []

class Item(BaseModel):
    text: str
    is_done: bool = False

@app.post("/items")
def create_item(item: Item):
    items.append(item)
    return item

@app.get("/items/{item_id}", response_model=Item)
def get_item(item_id: int):
    if item_id < len(items):
        return items[item_id]
    else:
        return {"error": f"Item {item_id} not found"}

@app.get("/items", response_model=list[Item])
def list_items(limit: int = 10):
    return items[0:limit]