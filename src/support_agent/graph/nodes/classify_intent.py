KEYWORDS = {
    "refund": ["refund", "return", "money back", "replacement"],
    "billing": ["bill", "billing", "invoice", "payment", "charge"],
    "order_status": ["order", "delivery", "tracking", "track", "dispatch", "shipping"],
    "technical": ["password", "login", "error", "bug", "not working", "reset"],
}


def classify_intent(state):
    question = state["question"].lower()
    for intent, words in KEYWORDS.items():
        if any(word in question for word in words):
            return {"intent": intent}
    return {"intent": "general"}
