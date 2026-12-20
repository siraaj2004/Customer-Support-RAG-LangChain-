"""Simple in-memory checkpoint store (per-customer state snapshots)."""


class InMemoryCheckpointer:
    def __init__(self):
        self._store = {}

    def save(self, thread_id, state):
        self._store[thread_id] = dict(state)

    def load(self, thread_id):
        return dict(self._store.get(thread_id, {}))


_checkpointer = InMemoryCheckpointer()


def get_checkpointer():
    return _checkpointer
