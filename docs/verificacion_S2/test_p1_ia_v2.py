# Pruebas que entregó la IA (6)
from p1_v2 import calcular_total
def test_vacio(): assert calcular_total([]) == 0
def test_un_item_sin_iva(): assert calcular_total([{"precio": 1000, "cantidad": 2}], iva=0) == 2000
def test_con_iva(): assert calcular_total([{"precio": 1000, "cantidad": 1}]) == 1190
def test_descuento(): assert calcular_total([{"precio": 1000, "cantidad": 1}], descuento=10, iva=0) == 900
def test_descuento_e_iva(): assert calcular_total([{"precio": 1000, "cantidad": 1}], descuento=10) == 1071
def test_varios(): assert calcular_total([{"precio": 500, "cantidad": 2}, {"precio": 250, "cantidad": 4}], iva=0) == 2000
