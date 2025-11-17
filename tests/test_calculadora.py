from src.calculadora import somar

def test_somar_positivos():
    """Testa soma de dois números positivos"""
    assert somar(2, 3) == 5

def test_somar_com_zero():
    """Testa soma com zero"""
    assert somar(5, 0) == 5

def test_somar_negativos():
    """Testa soma com números negativos"""
    assert somar(-2, -3) == -5

def test_somar_misto():
    """Testa soma de número positivo com negativo"""
    assert somar(10, -5) == 5
