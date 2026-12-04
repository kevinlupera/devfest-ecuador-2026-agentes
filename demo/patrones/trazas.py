"""Spans con ID de ejecución (atributo `run_id`) y conteo de tokens en spans LLM."""
from contextlib import contextmanager

ATRIBUTO_ID = "run_id"


@contextmanager
def iniciar_span(tracer, nombre: str, id_ejecucion: str, tokens_entrada=None, tokens_salida=None):
    with tracer.start_as_current_span(nombre) as span:
        span.set_attribute(ATRIBUTO_ID, id_ejecucion)
        if tokens_entrada is not None:
            span.set_attribute("tokens.entrada", tokens_entrada)
        if tokens_salida is not None:
            span.set_attribute("tokens.salida", tokens_salida)
        yield span


def verificar_id_ejecucion(spans, id_ejecucion: str) -> None:
    sin_id = [s.name for s in spans if s.attributes.get(ATRIBUTO_ID) != id_ejecucion]
    assert not sin_id, f"Spans sin ID de ejecución: {sin_id}"
