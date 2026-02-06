from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class Item(BaseModel):
    name: str
    value: int

@app.get("/")
def read_root():
    return {"message": "Hello World"}


@app.post("/items/")
def create_item(item: Item | None = None):
    return {"message:": f"Item recibido: {item.name} con valor de {item.value} de oro"}

