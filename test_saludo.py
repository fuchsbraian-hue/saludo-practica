from saludo import construir_saludo


def test_construir_saludo_incluye_el_nombre():
    resultado = construir_saludo("Ana")
    assert "Ana" in resultado
