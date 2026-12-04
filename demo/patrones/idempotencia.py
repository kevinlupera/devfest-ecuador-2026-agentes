"""Efecto en el backend protegido por clave de idempotencia UNIQUE en SQLite."""
import sqlite3


class Reembolsos:
    def __init__(self, ruta):
        self.ruta = str(ruta)
        with sqlite3.connect(self.ruta) as c:
            c.execute("CREATE TABLE IF NOT EXISTS reembolsos (clave TEXT UNIQUE, "
                      "pedido TEXT, monto REAL)")

    def emitir(self, id_ejecucion: str, paso: str, pedido: str, monto: float) -> str:
        clave = f"{id_ejecucion}:{paso}"
        # timeout alto: los hilos concurrentes esperan el cerrojo de escritura
        with sqlite3.connect(self.ruta, timeout=30) as c:
            # INSERT OR IGNORE: la restricción UNIQUE decide, no un "if" en Python.
            c.execute("INSERT OR IGNORE INTO reembolsos VALUES (?, ?, ?)", (clave, pedido, monto))
            (rowid,) = c.execute("SELECT rowid FROM reembolsos WHERE clave = ?", (clave,)).fetchone()
        return f"RF-{rowid}"

    def total_efectos(self) -> int:
        with sqlite3.connect(self.ruta) as c:
            return c.execute("SELECT COUNT(*) FROM reembolsos").fetchone()[0]
