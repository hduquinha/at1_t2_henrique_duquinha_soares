from fastapi import FastAPI, HTTPException

app = FastAPI()

banco_de_dados = {
    1: {"item_id": 1, "nome": "Item 1"},
    2: {"item_id": 2, "nome": "Item 2"}
}

@app.get("/items/{item_id}")
def ler_item(item_id: int):
    if item_id in banco_de_dados:
        return banco_de_dados[item_id]
    
    raise HTTPException(status_code=404, detail="Item não existe")
