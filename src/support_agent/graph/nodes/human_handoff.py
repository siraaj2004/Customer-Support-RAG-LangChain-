from support_agent.services.ticket_service import create_ticket


def human_handoff(state):
    ticket = create_ticket(state.get("customer_id", "guest"), state.get("question", ""))
    return {
        "answer": ("I could not find a reliable answer in our help documents, so I have "
                   f"created support ticket #{ticket['ticket_id']} and a human support "
                   "agent will follow up with you."),
        "need_human": True,
        "verified": False,
    }
