from langgraph.checkpoint.sqlite import SqliteSaver
from contextlib import contextmanager

@contextmanager
def get_checkpointer():

    with SqliteSaver.from_conn_string(
        "checkpoints.db"
    ) as checkpointer:
        yield checkpointer