"""Local-only in-memory inventory API starter."""
from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel, Field
from threading import Lock

app = FastAPI(title="Inventory API", version="1.0.0")
items: dict[int, dict] = {1: {"id": 1, "name": "Desk lamp", "price": 899}}
lock = Lock()

class Item(BaseModel):
    name: str = Field(min_length=1, max_length=120)
    price: float = Field(ge=0, allow_inf_nan=False)

@app.get("/health")
def health():
    return {"status": "ok"}

@app.get("/items")
def list_items():
    with lock:
        return [v.copy() for v in items.values()]

@app.get("/items/{item_id}")
def get_item(item_id: int):
    with lock:
        if item_id not in items:
            raise HTTPException(404, "Item not found")
        return items[item_id].copy()

@app.post("/items", status_code=status.HTTP_201_CREATED)
def create_item(item: Item):
    with lock:
        item_id = max(items, default=0) + 1
        result = {"id": item_id, **item.model_dump()}
        items[item_id] = result
        return result.copy()

@app.patch("/items/{item_id}")
def update_item(item_id: int, item: Item):
    with lock:
        if item_id not in items:
            raise HTTPException(404, "Item not found")
        items[item_id] = {"id": item_id, **item.model_dump()}
        return items[item_id].copy()

@app.delete("/items/{item_id}", status_code=204)
def delete_item(item_id: int):
    with lock:
        if item_id not in items:
            raise HTTPException(404, "Item not found")
        del items[item_id]
