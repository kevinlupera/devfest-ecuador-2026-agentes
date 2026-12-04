import pytest

from patrones.checkpoint import Checkpoint, reanudar


def test_reanudar_no_repite_pasos_completados(tmp_path):
    cp = Checkpoint(tmp_path / "cp.db")
    llamadas = {"cobrar": 0, "notificar": 0}
    caer = {"activo": True}

    def cobrar():
        llamadas["cobrar"] += 1
        return "cobro-1"

    def notificar():
        llamadas["notificar"] += 1
        if caer["activo"]:
            raise RuntimeError("caída simulada en el paso 2")
        return "ok"

    pasos = [("cobrar", cobrar), ("notificar", notificar)]
    with pytest.raises(RuntimeError):
        reanudar(cp, "ej-1", pasos)

    caer["activo"] = False
    resultado = reanudar(cp, "ej-1", pasos)

    assert llamadas == {"cobrar": 1, "notificar": 2}  # el paso 1 corrió una sola vez
    assert resultado == {"cobrar": "cobro-1", "notificar": "ok"}


def test_checkpoint_sobrevive_a_reabrir_la_base(tmp_path):
    Checkpoint(tmp_path / "cp.db").guardar("ej-2", "paso1", "x")
    assert Checkpoint(tmp_path / "cp.db").completados("ej-2") == {"paso1": "x"}
