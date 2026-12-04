"""Registro durable de pasos en SQLite: reanudar sin repetir lo ya hecho."""
import json
import sqlite3


class Checkpoint:
    def __init__(self, ruta):
        self.ruta = str(ruta)
        with sqlite3.connect(self.ruta) as c:
            c.execute("CREATE TABLE IF NOT EXISTS pasos (ejecucion TEXT, paso TEXT, "
                      "resultado TEXT, PRIMARY KEY (ejecucion, paso))")

    def guardar(self, ejecucion: str, paso: str, resultado) -> None:
        with sqlite3.connect(self.ruta) as c:
            c.execute("INSERT OR REPLACE INTO pasos VALUES (?, ?, ?)",
                      (ejecucion, paso, json.dumps(resultado)))

    def completados(self, ejecucion: str) -> dict:
        with sqlite3.connect(self.ruta) as c:
            filas = c.execute("SELECT paso, resultado FROM pasos WHERE ejecucion = ?",
                              (ejecucion,)).fetchall()
        return {p: json.loads(r) for p, r in filas}


def reanudar(cp: Checkpoint, ejecucion: str, pasos: list) -> dict:
    """Ejecuta [(nombre, funcion)] saltando los pasos ya completados."""
    hechos = cp.completados(ejecucion)
    for nombre, fn in pasos:
        if nombre not in hechos:
            hechos[nombre] = fn()
            cp.guardar(ejecucion, nombre, hechos[nombre])
    return hechos
