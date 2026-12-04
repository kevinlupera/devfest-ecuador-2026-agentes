"""Una clave por agente + unión explícita. Sin dependencias de framework."""
import threading

_cerrojo = threading.Lock()


def escribir_compartido(estado: dict, clave: str, valor) -> None:
    """Anti-patrón: varios agentes sobre la misma clave; gana la última escritura."""
    estado[clave] = valor


def escribir_propio(estado: dict, agente: str, valor) -> None:
    """Patrón: cada agente escribe solo bajo su propia clave, una única vez."""
    with _cerrojo:
        if agente in estado:
            raise KeyError(f"El agente '{agente}' ya escribió su clave")
        estado[agente] = valor


def unir(estado: dict) -> dict:
    """Paso de unión explícito: lo decide el código, no el orden de llegada."""
    return dict(estado)
