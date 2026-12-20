from support_agent.graph.edges import documents_route, verify_route
from support_agent.graph.nodes.classify_intent import classify_intent
from support_agent.graph.nodes.generate_answer import generate_answer
from support_agent.graph.nodes.grade_documents import grade_documents
from support_agent.graph.nodes.human_handoff import human_handoff
from support_agent.graph.nodes.rerank import rerank_node
from support_agent.graph.nodes.retrieve import retrieve_documents
from support_agent.graph.nodes.verify_answer import verify_answer
from support_agent.graph.state import SupportState
from support_agent.memory.checkpointer import get_checkpointer


def build_graph():
    from langgraph.graph import END, StateGraph
    graph = StateGraph(SupportState)
    graph.add_node("classify", classify_intent)
    graph.add_node("retrieve", retrieve_documents)
    graph.add_node("rerank", rerank_node)
    graph.add_node("grade", grade_documents)
    graph.add_node("generate", generate_answer)
    graph.add_node("verify", verify_answer)
    graph.add_node("handoff", human_handoff)
    graph.set_entry_point("classify")
    graph.add_edge("classify", "retrieve")
    graph.add_edge("retrieve", "rerank")
    graph.add_edge("rerank", "grade")
    graph.add_conditional_edges("grade", documents_route, {"generate": "generate", "handoff": "handoff"})
    graph.add_edge("generate", "verify")
    graph.add_conditional_edges("verify", verify_route, {"end": END, "handoff": "handoff"})
    graph.add_edge("handoff", END)
    return graph.compile(checkpointer=get_checkpointer())
