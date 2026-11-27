# Mis 4 casos límite
import pytest
from decimal import Decimal
from p1_v2 import calcular_total
def test_redondeo_medio(): assert calcular_total([{"precio": 2.675, "cantidad": 1}], iva=0) == Decimal("2.68")
def test_cantidad_negativa():
    with pytest.raises(ValueError): calcular_total([{"precio": 1000, "cantidad": -2}])
def test_descuento_mayor_a_100():
    with pytest.raises(ValueError): calcular_total([{"precio": 1000, "cantidad": 1}], descuento=120)
def test_precio_negativo():
    with pytest.raises(ValueError): calcular_total([{"precio": -500, "cantidad": 1}])
