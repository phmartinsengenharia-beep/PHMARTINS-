import pytest
from calculadora import calcular

def test_oraculo_1():
    r = calcular([{"descricao":"Aço","quantidade":100,"unidade":"kg","preco_unitario":18.50}], bdi_percentual=20)
    assert r["subtotal"] == 1850.00 and r["bdi"] == 370.00 and r["total"] == 2220.00

def test_oraculo_2():
    r = calcular([
        {"descricao":"Aço","quantidade":100,"unidade":"kg","preco_unitario":18.50},
        {"descricao":"Perfil","quantidade":50,"unidade":"m","preco_unitario":42.00},
    ], bdi_percentual=15, desconto_percentual=5)
    assert r["subtotal"] == 3950.00 and r["bdi"] == 592.50
    assert r["desconto"] == 227.13 and r["total"] == 4315.37

def test_oraculo_3_vazia():
    assert calcular([])["total"] == 0.00

def test_oraculo_4_quantidade_invalida():
    with pytest.raises(ValueError):
        calcular([{"descricao":"X","quantidade":0,"unidade":"un","preco_unitario":10}])
