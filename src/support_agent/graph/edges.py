def documents_route(state):
    return "generate" if state.get("documents") else "handoff"


def verify_route(state):
    return "end" if state.get("verified") else "handoff"
