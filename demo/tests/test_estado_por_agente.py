import threading

from patrones.estado_por_agente import escribir_compartido, escribir_propio, unir


def _en_paralelo(*tareas):
    hilos = [threading.Thread(target=t) for t in tareas]
    for h in hilos:
        h.start()
    for h in hilos:
        h.join()


def test_clave_compartida_pierde_un_hallazgo():
    estado = {}
    # Fallo inyectado: dos agentes escriben la misma clave; gana la última escritura.
    escribir_compartido(estado, "hallazgos", "pedido A-1042")
    escribir_compartido(estado, "hallazgos", "politica 30 dias")
    assert estado["hallazgos"] == "politica 30 dias"  # se perdió el hallazgo del pedido


def test_una_clave_por_agente_conserva_ambos():
    estado = {}
    _en_paralelo(
        lambda: escribir_propio(estado, "investigador_pedidos", "pedido A-1042"),
        lambda: escribir_propio(estado, "investigador_politicas", "politica 30 dias"),
    )
    assert unir(estado) == {
        "investigador_pedidos": "pedido A-1042",
        "investigador_politicas": "politica 30 dias",
    }


def test_agente_no_puede_escribir_clave_ajena():
    import pytest

    estado = {}
    escribir_propio(estado, "a", 1)
    with pytest.raises(KeyError):
        escribir_propio(estado, "a", 2)
