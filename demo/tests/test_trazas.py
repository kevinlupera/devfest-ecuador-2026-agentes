import pytest
from opentelemetry.sdk.trace import TracerProvider
from opentelemetry.sdk.trace.export import SimpleSpanProcessor
from opentelemetry.sdk.trace.export.in_memory_span_exporter import InMemorySpanExporter

from patrones.trazas import ATRIBUTO_ID, iniciar_span, verificar_id_ejecucion


@pytest.fixture
def exportador():
    exp = InMemorySpanExporter()
    prov = TracerProvider()
    prov.add_span_processor(SimpleSpanProcessor(exp))
    return exp, prov.get_tracer("test")


def test_todos_los_spans_llevan_id_y_los_llm_tokens(exportador):
    exp, tracer = exportador
    with iniciar_span(tracer, "clasificador", "ej-7"):
        pass
    with iniciar_span(tracer, "llm", "ej-7", tokens_entrada=120, tokens_salida=30):
        pass
    spans = exp.get_finished_spans()
    verificar_id_ejecucion(spans, "ej-7")
    llm = [s for s in spans if s.name == "llm"][0]
    assert llm.attributes["tokens.entrada"] == 120
    assert llm.attributes["tokens.salida"] == 30


def test_un_span_sin_id_falla_la_verificacion(exportador):
    exp, tracer = exportador
    with iniciar_span(tracer, "ok", "ej-7"):
        pass
    with tracer.start_as_current_span("huerfano"):  # fallo inyectado: span sin id
        pass
    with pytest.raises(AssertionError, match="huerfano"):
        verificar_id_ejecucion(exp.get_finished_spans(), "ej-7")
    assert ATRIBUTO_ID == "run_id"
