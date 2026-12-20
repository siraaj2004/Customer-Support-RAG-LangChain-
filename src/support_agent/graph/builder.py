"""LangChain (LCEL) chain builder for the customer support workflow.

The workflow is a plain LangChain chain: each step is a RunnableLambda
that updates the shared state dict, and RunnableBranch routes to human
handoff when no documents are found or the answer cannot be verified.
"""
from langchain_core.runnables import RunnableBranch, RunnableLambda

from support_agent.graph.edges import documents_route, verify_route
from support_agent.graph.nodes.classify_intent import classify_intent
from support_agent.graph.nodes.generate_answer import generate_answer
from support_agent.graph.nodes.grade_documents import grade_documents
from support_agent.graph.nodes.human_handoff import human_handoff
from support_agent.graph.nodes.rerank import rerank_node
from support_agent.graph.nodes.retrieve import retrieve_documents
from support_agent.graph.nodes.verify_answer import verify_answer


def _step(node):
    """Wrap a state -> updates function as a LangChain RunnableLambda step."""
    def run(state):
        state = dict(state)
        state.update(node(state))
        return state
    return RunnableLambda(run)


def build_chain():
    """Build the LangChain chain: classify -> retrieve -> rerank -> grade
    -> (generate -> verify) or human handoff."""
    generate_and_verify = (
        _step(generate_answer)
        | _step(verify_answer)
        | RunnableBranch(
            (lambda state: verify_route(state) == "handoff", _step(human_handoff)),
            RunnableLambda(lambda state: state),
        )
    )
    return (
        _step(classify_intent)
        | _step(retrieve_documents)
        | _step(rerank_node)
        | _step(grade_documents)
        | RunnableBranch(
            (lambda state: documents_route(state) == "handoff", _step(human_handoff)),
            generate_and_verify,
        )
    )
