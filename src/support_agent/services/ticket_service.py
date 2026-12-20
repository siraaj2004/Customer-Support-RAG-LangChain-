import itertools
import threading

_tickets = {}
_counter = itertools.count(1)
_lock = threading.Lock()


def create_ticket(customer_id, issue):
    with _lock:
        ticket_id = next(_counter)
        _tickets[ticket_id] = {"ticket_id": ticket_id, "customer_id": customer_id,
                               "issue": issue, "status": "Open"}
        return dict(_tickets[ticket_id])


def get_ticket(ticket_id):
    ticket = _tickets.get(ticket_id)
    return dict(ticket) if ticket else None
