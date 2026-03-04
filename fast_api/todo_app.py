from fastapi import FastAPI

app = FastAPI()
items = []

@app.post("/items")
def create_item(item: str):
    items.append(item)
    return item

@app.get("/items/{item_id}")
def get_item(item_id: int):
    if item_id < len(items):
        return items[item_id]
    else:
        return {"error": f"Item {item_id} not found"}