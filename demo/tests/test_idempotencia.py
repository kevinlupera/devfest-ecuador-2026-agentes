import threading

from patrones.idempotencia import Reembolsos


def test_misma_clave_dos_veces_un_solo_efecto(tmp_path):
    r = Reembolsos(tmp_path / "r.db")
    a = r.emitir("ej-1", "reembolso", "A-1042", 59.90)
    b = r.emitir("ej-1", "reembolso", "A-1042", 59.90)
    assert a == b
    assert r.total_efectos() == 1


def test_diez_hilos_concurrentes_un_solo_efecto(tmp_path):
    r = Reembolsos(tmp_path / "r.db")
    resultados = []

    def llamar():
        resultados.append(r.emitir("ej-2", "reembolso", "A-1042", 59.90))

    hilos = [threading.Thread(target=llamar) for _ in range(10)]
    for h in hilos:
        h.start()
    for h in hilos:
        h.join()

    assert r.total_efectos() == 1
    assert len(set(resultados)) == 1


def test_claves_distintas_efectos_distintos(tmp_path):
    r = Reembolsos(tmp_path / "r.db")
    r.emitir("ej-1", "reembolso", "A-1", 10)
    r.emitir("ej-2", "reembolso", "A-2", 10)
    assert r.total_efectos() == 2
