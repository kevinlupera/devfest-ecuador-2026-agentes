import pytest

from patrones.presupuesto import Presupuesto, PresupuestoExcedido


def test_corte_por_agente():
    p = Presupuesto(por_agente=100, global_=1000)
    p.consumir("redactor", 60)
    with pytest.raises(PresupuestoExcedido) as e:
        p.consumir("redactor", 50)
    assert e.value.alcance == "redactor"
    assert p.usado_por_agente["redactor"] == 60  # el consumo rechazado no se registra
    p.consumir("clasificador", 90)  # otro agente sigue operando


def test_corte_global():
    p = Presupuesto(por_agente=100, global_=150)
    p.consumir("a", 90)
    p.consumir("b", 40)
    with pytest.raises(PresupuestoExcedido) as e:
        p.consumir("c", 30)
    assert e.value.alcance == "global"
    assert p.usado_global == 130
