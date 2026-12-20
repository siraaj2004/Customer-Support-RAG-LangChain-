from support_agent.graph.edges import documents_route, verify_route
from support_agent.graph.nodes.classify_intent import classify_intent
from support_agent.graph.nodes.generate_answer import generate_answer
from support_agent.graph.nodes.grade_documents import grade_documents
from support_agent.graph.nodes.human_handoff import human_handoff
from support_agent.graph.nodes.rerank import rerank_node
from support_agent.graph.nodes.retrieve import retrieve_documents
from support_agent.graph.nodes.verify_answer import verify_answer
from support_agent.memory.conversation_memory import save_message
from support_agent.security.pii_redaction import redact_pii

_workflow = None
_workflow_checked = False


def get_workflow():
    """Compiled LangGraph workflow, or None when langgraph is not installed."""
    global _workflow, _workflow_checked
    if not _workflow_checked:
        _workflow_checked = True
        try:
            from support_agent.graph.builder import build_graph
            _workflow = build_graph()
        except ImportError:
            _workflow = None
    return _workflow


def _run_sequential(state):
    for node in (classify_intent, retrieve_documents, rerank_node, grade_documents):
        state.update(node(state))
    if documents_route(state) == "handoff":
        state.update(human_handoff(state))
        return state
    state.update(generate_answer(state))
    state.update(verify_answer(state))
    if verify_route(state) == "handoff":
        state.update(human_handoff(state))
    return state


def run_workflow(question, customer_id="guest"):
    state = {"question": redact_pii(question), "customer_id": customer_id, "need_human": False}
    workflow = get_workflow()
    if workflow is not None:
        result = workflow.invoke(state, config={"configurable": {"thread_id": customer_id}})
    else:
        result = _run_sequential(state)
    save_message(customer_id, "user", state["question"])
    save_message(customer_id, "assistant", result.get("answer", ""))
    return result
