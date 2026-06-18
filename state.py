"""Shared state definition for the Meeting Assistant graph.

LangGraph passes a single state object from node to node. Each node receives
the current state and returns a dictionary containing only the fields it wants
to update.
"""

from typing import TypedDict


class MeetingState(TypedDict, total=False):
    """State carried through the LangGraph workflow.

    total=False keeps the initial state simple. At the beginning of the graph
    we only know the input file path. Later nodes add transcript, summary,
    action items, and report path as the workflow progresses.
    """

    file_path: str
    transcript: str
    summary: str
    action_items: str
    report_path: str
