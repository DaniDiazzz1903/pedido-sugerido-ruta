# Pruebas que entregó la IA para sugerir_pedido (antes del código)
import pytest
from p5_impl import sugerir_pedido

def test_promedio_exacto():
    assert sugerir_pedido([2, 4, 6]) == 4

def test_redondea_hacia_arriba():
    assert sugerir_pedido([1, 2]) == 2

def test_sin_historial():
    assert sugerir_pedido([]) == 0

def test_usa_solo_las_ultimas_tres():
    assert sugerir_pedido([5, 5, 5, 5, 1]) == 4

def test_cantidad_negativa():
    with pytest.raises(ValueError):
        sugerir_pedido([3, -1, 2])

def test_todo_en_cero():
    assert sugerir_pedido([0, 0, 0]) == 0
