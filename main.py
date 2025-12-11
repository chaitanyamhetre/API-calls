from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()

# Data model
class Item(BaseModel):
    id: int
    name: str
    price: float

items_db = []

@app.get("/items")
def get_items():
    return items_db

@app.post("/items")
def create_item(item: Item):
    items_db.append(item)
    return {"message": "Item added", "item": item}

@app.put("/items/{item_id}")
def update_item(item_id: int, updated_item: Item):
    for i, item in enumerate(items_db):
        if item.id == item_id:
            items_db[i] = updated_item
            return {"message": "Item updated", "item": updated_item}
    raise HTTPException(status_code=404, detail="Item not found")

@app.delete("/items/{item_id}")
def delete_item(item_id: int):
    for i, item in enumerate(items_db):
        if item.id == item_id:
            deleted = items_db.pop(i)
            return {"message": "Item deleted", "item": deleted}
    raise HTTPException(status_code=404, detail="Item not found")
