from fastapi.testclient import TestClient
from app.main import app
import time
import json

client = TestClient(app)

def test_e2e_full_producto_lifecycle():

    # Paso 1: Crear categoría para asociar el producto
    cat_nombre = f"E2E-CAT {int(time.time())}"
    res_cat = client.post("/categorias", params={"nombre": cat_nombre})
    assert res_cat.status_code == 200
    categoria = res_cat.json()
    categoria_id = categoria["id"]

    print("\nCategoría para producto creada:")
    print(json.dumps(categoria, indent=4))


    # Paso 2: Crear producto
    prod_nombre = f"Producto E2E {int(time.time())}"

    res_prod = client.post("/productos", params={
        "nombre": prod_nombre,
        "categoria_id": categoria_id
    })

    assert res_prod.status_code == 200
    producto_creado = res_prod.json()
    producto_id = producto_creado["id"]

    print("\nProducto creado:")
    print(json.dumps(producto_creado, indent=4))


    # Lista de productos después de crear
    res_all_after_create = client.get("/productos")
    lista_after_create = res_all_after_create.json()
    print("\nLista de productos después de crear:")
    print(json.dumps(lista_after_create, indent=4))
    print(f"Total de productos: {len(lista_after_create)}")


    # Paso 3: Actualizar producto (PUT)
    prod_nombre_update = f"{prod_nombre} UPDATED"

    res_update = client.put("/productos", params={
        "id": producto_id,
        "nombre": prod_nombre_update
    })

    assert res_update.status_code == 200
    producto_actualizado = res_update.json()

    print("\nProducto actualizado:")
    print(json.dumps(producto_actualizado, indent=4))


    # Lista de productos después de actualizar
    res_all_after_update = client.get("/productos")
    lista_after_update = res_all_after_update.json()
    print("\nLista de productos después de actualizar:")
    print(json.dumps(lista_after_update, indent=4))
    print(f"Total de productos: {len(lista_after_update)}")

    assert producto_actualizado["nombre"] == prod_nombre_update


    # Paso 4: Eliminar producto (DELETE)
    res_delete = client.delete(f"/productos/{producto_id}")
    assert res_delete.status_code == 200

    print("\nProducto eliminado:")
    print(res_delete.json())


    # Lista de productos después de eliminar
    res_all_after_delete = client.get("/productos")
    lista_after_delete = res_all_after_delete.json()
    print("\nLista de productos después de eliminar:")
    print(json.dumps(lista_after_delete, indent=4))
    print(f"Total de productos: {len(lista_after_delete)}")

    assert not any(p["id"] == producto_id for p in lista_after_delete)
