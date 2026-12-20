from typing import TypedDict


class SupportState(TypedDict, total=False):
    question: str
    customer_id: str
    intent: str
    documents: list
    answer: str
    verified: bool
    need_human: bool
    sources: list
