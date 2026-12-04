"""Presupuesto de tokens por agente y global. Al excederse lanza PresupuestoExcedido."""
import threading


class PresupuestoExcedido(Exception):
    def __init__(self, alcance: str, limite: int):
        super().__init__(f"Presupuesto de tokens excedido en '{alcance}' (límite {limite})")
        self.alcance = alcance


class Presupuesto:
    def __init__(self, por_agente: int, global_: int):
        self.por_agente, self.global_ = por_agente, global_
        self.usado_por_agente: dict[str, int] = {}
        self.usado_global = 0
        self._cerrojo = threading.Lock()

    def consumir(self, agente: str, tokens: int) -> None:
        with self._cerrojo:
            if self.usado_global + tokens > self.global_:
                raise PresupuestoExcedido("global", self.global_)
            if self.usado_por_agente.get(agente, 0) + tokens > self.por_agente:
                raise PresupuestoExcedido(agente, self.por_agente)
            self.usado_global += tokens
            self.usado_por_agente[agente] = self.usado_por_agente.get(agente, 0) + tokens
