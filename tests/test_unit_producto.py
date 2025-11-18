from unittest.mock import patch
from app.crud import create_producto_db
import json

# BASE DE DATOS MOCK
MOCK_DB_DATA = {
    "categorias": [
        {"id": 1, "nombre": "Electronica"},
        {"id": 2, "nombre": "Celulares"}
    ],
    "productos": [
        {"id": 1, "nombre": "Smartphone", "categoria_id": 1},
        {"id": 2, "nombre": "Iphone 13", "categoria_id": 2}
    ]
}

# TEST INTEGRACIÓN: create_producto_db
def test_integration_create_producto_logic():
    
    nombre_prod = "producto unitario"
    categoria_id = 1  # existe

    with patch("app.crud._load_db", return_value=MOCK_DB_DATA.copy()) as mock_load, \
         patch("app.crud._save_db") as mock_save:

        resultado = create_producto_db(nombre_prod, categoria_id)

        # Validación básica
        assert resultado['nombre'] == nombre_prod
        assert resultado['categoria_id'] == categoria_id
        assert resultado['id'] == 3  # IDs empiezan desde 1 y 2

        mock_save.assert_called_once()

        datos_guardados = mock_save.call_args[0][0]

        print("\n---- Datos guardados en MOCK DB (producto) ----")
        print(json.dumps(datos_guardados, indent=4))
        print("---------------------------------------------------")

        # Asegurar que se agregó
        assert any(p['nombre'] == nombre_prod for p in datos_guardados['productos'])


# TEST ERROR: categoría inexistente
def test_create_producto_categoria_inexistente():
    with patch("app.crud._load_db", return_value=MOCK_DB_DATA.copy()):

        resultado = create_producto_db("productoX", 999)

        assert "error" in resultado
        assert resultado["error"] == "Categoría no encontrada"
