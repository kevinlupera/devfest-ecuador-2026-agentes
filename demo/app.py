"""Traceability demo: a customer complaint flows through several agents and
ends in a refund that the backend (not the LLM) confirms.

Run:  uv run app.py [--run-id RUN_ID]
Traces go to a local Phoenix at http://localhost:6006.
"""

import argparse
import asyncio
import os
import uuid

os.environ.setdefault("OLLAMA_API_BASE", "http://localhost:11434")

from phoenix.otel import register

register(project_name="reclamos-ecommerce", auto_instrument=True)

from google.adk.agents import LlmAgent, ParallelAgent, SequentialAgent
from google.adk.models.lite_llm import LiteLlm
from google.adk.runners import InMemoryRunner
from google.genai import types
from openinference.instrumentation import using_attributes

MODEL = LiteLlm(model=os.getenv("DEMO_MODEL", "ollama_chat/qwen2.5:7b"))

# --- "Backend": the source of truth. Fake data, no real PII. ---
ORDERS = {"A-1042": {"cliente": "Cliente Demo", "total": 59.90, "estado": "entregado_danado"}}
REFUNDS: dict[str, str] = {}  # idempotency key -> refund id
# ponytail: in-memory store; a real backend uses a DB unique constraint on the key.


def consultar_pedido(pedido_id: str) -> dict:
    """Returns the order with the given id from the order service."""
    return ORDERS.get(pedido_id, {"error": "pedido_no_encontrado"})


def politica_reembolso() -> dict:
    """Returns the refund policy for damaged products."""
    return {"producto_danado": "reembolso completo dentro de 30 dias", "requisito": "pedido entregado"}


def emitir_reembolso(pedido_id: str, monto: float, id_ejecucion: str) -> dict:
    """Issues a refund. The backend validates it and is idempotent per id_ejecucion."""
    key = f"{id_ejecucion}:reembolso"
    if key in REFUNDS:
        return {"estado": "ya_procesado", "reembolso_id": REFUNDS[key]}
    order = ORDERS.get(pedido_id)
    if not order or monto > order["total"]:
        return {"estado": "rechazado", "motivo": "pedido o monto invalido"}
    REFUNDS[key] = f"RF-{uuid.uuid4().hex[:6]}"
    return {"estado": "confirmado", "reembolso_id": REFUNDS[key]}


clasificador = LlmAgent(
    name="clasificador",
    model=MODEL,
    instruction="Clasifica el reclamo del cliente. Responde en español con una sola línea: categoría y prioridad.",
    output_key="clasificacion",
)
investigador_pedidos = LlmAgent(
    name="investigador_pedidos",
    model=MODEL,
    instruction="Find the order mentioned in the complaint using consultar_pedido. Summarize it in one line.",
    tools=[consultar_pedido],
    output_key="hallazgos_pedido",  # one key per agent: nobody overwrites anybody
)
investigador_politicas = LlmAgent(
    name="investigador_politicas",
    model=MODEL,
    instruction="Check the refund policy with politica_reembolso. Summarize it in one line.",
    tools=[politica_reembolso],
    output_key="hallazgos_politica",
)
reembolsador = LlmAgent(
    name="reembolsador",
    model=MODEL,
    instruction=(
        "Order: {hallazgos_pedido}\nPolicy: {hallazgos_politica}\n"
        "If the policy allows it, call emitir_reembolso with pedido_id, the order total as monto, "
        "and id_ejecucion='{id_ejecucion}'. Report the tool result exactly."
    ),
    tools=[emitir_reembolso],
    output_key="resultado_reembolso",
)
redactor = LlmAgent(
    name="redactor",
    model=MODEL,
    instruction=(
        "Write a short reply to the customer in Spanish. Only mention a refund if this "
        "backend result says confirmado or ya_procesado: {resultado_reembolso}"
    ),
    output_key="respuesta",
)

root_agent = SequentialAgent(
    name="flujo_reclamo",
    sub_agents=[
        clasificador,
        ParallelAgent(name="investigadores", sub_agents=[investigador_pedidos, investigador_politicas]),
        reembolsador,
        redactor,
    ],
)

COMPLAINT = "Mi pedido A-1042 llegó roto. Quiero que me devuelvan el dinero."


async def run(run_id: str, attempt: int) -> None:
    runner = InMemoryRunner(agent=root_agent, app_name="devfest")
    session = await runner.session_service.create_session(
        app_name="devfest", user_id="demo-user", state={"id_ejecucion": run_id}
    )
    message = types.Content(role="user", parts=[types.Part.from_text(text=COMPLAINT)])
    # run_id travels on every span: search it in Phoenix to see the whole execution.
    with using_attributes(session_id=run_id, metadata={"id_ejecucion": run_id, "intento": attempt}):
        async for event in runner.run_async(
            user_id="demo-user", session_id=session.id, new_message=message
        ):
            if event.content and event.content.parts and event.content.parts[0].text:
                print(f"[{event.author}] {event.content.parts[0].text.strip()}")


async def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--run-id", default=f"ejec-{uuid.uuid4().hex[:4]}")
    args = parser.parse_args()
    print(f"id_ejecucion = {args.run_id}")
    await run(args.run_id, attempt=1)
    print("\n--- Reintento con el MISMO ID de ejecución: el backend no debe reembolsar dos veces ---")
    await run(args.run_id, attempt=2)
    print(f"\nReembolsos en el backend: {REFUNDS}")
    assert len(REFUNDS) <= 1, "idempotencia rota: reembolso duplicado"


if __name__ == "__main__":
    asyncio.run(main())
