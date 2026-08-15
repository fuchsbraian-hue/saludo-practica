from saludo import construir_saludo


def test_construir_saludo_incluye_el_nombre():
    resultado = construir_saludo("Ana")
    assert "Ana" in resultado


def test_construir_saludo_formato_exacto():
    resultado = construir_saludo("Luis")
    assert resultado == "Hola, Luis! Bienvenido/a."
