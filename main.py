from fastapi import FastAPI
from typing import Dict
from pydantic import BaseModel

app = FastAPI()

class Item(BaseModel):
    name: str
    description: str

items: Dict[int, Item] = {}

@app.post("/")
async def create_item(item: Item):
    item_id = len(items) + 1
    items[item_id] = item
    return {"id": item_id, "item": item}

@app.get("/{item_id}")
async def read_item(item_id: int):
    item = items.get(item_id)
    if item:
        return {"id": item_id, "item": item}
    return {"error": "Item not found"}

@app.put("/{item_id}")
async def update_item(item_id: int, item: Item):
    if item_id in items:
        items[item_id] = item
        return {"id": item_id, "item": item}
    return {"error": "Item not found"}
@app.delete("/{item_id}")
async def delete_item(item_id: int):
    if item_id in items:
        del items[item_id]
        return {"message": "Item deleted"}
    return {"error": "Item not found"}
