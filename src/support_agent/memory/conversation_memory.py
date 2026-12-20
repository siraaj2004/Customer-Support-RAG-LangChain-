from collections import defaultdict

_history = defaultdict(list)
MAX_HISTORY = 10


def save_message(customer_id, role, message):
    _history[customer_id].append({"role": role, "message": message})
    _history[customer_id] = _history[customer_id][-MAX_HISTORY:]


def get_history(customer_id):
    return list(_history.get(customer_id, []))
