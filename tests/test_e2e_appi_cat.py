from fastapi.testclient import TestClient
from app.main import app
import time
import json

client = TestClient(app)

# E2E COMPLETO: CICLO DE VIDA DE CATEGORÍA
def test_e2e_full_categoria_lifecycle():
    cat_nombre = f"E2E Categoria {int(time.time())}"
    
    # Paso 1: Lista inicial
    response_get_initial = client.get("/categorias")
    initial_list = response_get_initial.json()
    initial_count = len(initial_list)

    print("\nE2E lista inicial de categorias")
    print(json.dumps(initial_list, indent=4))
    print(f"Número de categorías: {initial_count}")

    # Paso 2: Crear nueva categoría
    response_post = client.post("/categorias", params={"nombre": cat_nombre})
    assert response_post.status_code == 200
    categoria_creada = response_post.json()

    print("\nE2E categoría creada")
    print(json.dumps(categoria_creada, indent=4))

    # Paso 3: Lista final
    response_get_final = client.get("/categorias")
    lista_final = response_get_final.json()

    print("\nE2E lista final de categorías")
    print(json.dumps(lista_final, indent=4))
    print(f"Número de categorías: {len(lista_final)}")

    assert len(lista_final) == initial_count + 1
    assert any(c['nombre'] == cat_nombre for c in lista_final)
 