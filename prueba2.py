from fastapi import FastAPI
from typing import Optional

from prueba2 import read_info

app = FastAPI()

productos = [
    {"id": 1, "nombre": "mouse", "precio": 200},
    {"id": 2, "nombre": "Teclado", "precio": 522},
]

@app.get("/productos")
def obtener_productos():
    return {"productos": productos}

@app.get("/productos/{producto_id}")
def obtener_producto(producto_id: int):
    for p in productos:
        if p["id"] == producto_id:
            return {"producto_encontrado": p}
    return {"error": "producto no encontrado"}

@app.post("/productos")
def crear_producto(nuevo_producto: dict):
    nuevo_id = max([p["id"] for p in productos]) + 1
    nuevo_producto["id"] = nuevo_id
    productos.append(nuevo_producto)
    return {"mensaje": "producto creado", "producto": nuevo_producto}

@app.delete("/productos/{producto_id}")
def eliminar_producto(producto_id: int):
    for producto in productos:
        if producto["id"] == producto_id:
            productos.remove(producto)
            return {"mensaje": f"producto con id {producto_id} eliminado"}
    
    # Este return debe estar ALINEADO con el 'for'
    # Significa: "Si terminaste de buscar en todos y no saliste antes, entonces no existe"
    return {"error": "producto no encontrado"} 

