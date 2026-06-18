"""LangGraph workflow definition for Meeting Assistant.

The graph is intentionally linear:

START -> Read Transcript -> Meeting Analyst -> Action Item Agent -> Save Report -> END

There is no routing, looping, memory, or checkpointing. This keeps the example
focused on the core LangGraph idea: state moves through nodes.
"""

from langgraph.graph import END, START, StateGraph

from agents.action_item import action_item_agent_node
from agents.analyst import meeting_analyst_agent_node
from nodes.read_node import read_transcript_node
from nodes.save_node import save_report_node
from state import MeetingState


def build_graph():
    """Build and compile the Meeting Assistant LangGraph workflow."""

    graph = StateGraph(MeetingState)

    # Add each reusable node function to the graph with a readable name.
    graph.add_node("read_transcript", read_transcript_node)
    graph.add_node("meeting_analyst", meeting_analyst_agent_node)
    graph.add_node("action_item_agent", action_item_agent_node)
    graph.add_node("save_report", save_report_node)

    # Define the simple, one-way path through the graph.
    graph.add_edge(START, "read_transcript")
    graph.add_edge("read_transcript", "meeting_analyst")
    graph.add_edge("meeting_analyst", "action_item_agent")
    graph.add_edge("action_item_agent", "save_report")
    graph.add_edge("save_report", END)

    return graph.compile()
