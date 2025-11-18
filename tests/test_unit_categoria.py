from unittest.mock import patch
from app.crud import create_categoria_db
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

# TEST UNITARIO: create_categoria_db
def test_unit_create_categoria_logic():
    nombre_cat = "categoria unitaria"

    with patch("app.crud._load_db", return_value=MOCK_DB_DATA.copy()) as mock_load, \
         patch("app.crud._save_db") as mock_save:

        resultado = create_categoria_db(nombre_cat)

        # Validaciones
        assert resultado['nombre'] == nombre_cat
        assert resultado['id'] == 3  # El siguiente ID después del 1 y 2

        # Verifica que _save_db fue llamado
        mock_save.assert_called_once()

        datos_guardados = mock_save.call_args[0][0]

        print("\n---- Datos guardados en MOCK DB (categoria) ----")
        print(json.dumps(datos_guardados, indent=4))
        print("---------------------------------------------------")

        # Asegurar que se agregó
        assert any(cat['nombre'] == nombre_cat for cat in datos_guardados['categorias'])
