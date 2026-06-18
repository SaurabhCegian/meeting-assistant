"""LLM-based agent node for extracting action items.

This node demonstrates a second simple agent node. It reads information already
stored in graph state and asks the LLM to return structured markdown content.
"""

from langchain_core.prompts import ChatPromptTemplate
from langchain_openai import ChatOpenAI

from state import MeetingState


def create_action_item_agent(model: str = "gpt-4o-mini"):
    """Create a reusable LangChain chain for action item extraction."""

    prompt = ChatPromptTemplate.from_messages(
        [
            (
                "system",
                "You extract action items from meeting summaries. Return only "
                "markdown. Include task, owner, and deadline when available. "
                "Use 'Not specified' when an owner or deadline is missing.",
            ),
            (
                "human",
                "Extract action items from this meeting summary:\n\n{summary}",
            ),
        ]
    )

    llm = ChatOpenAI(model=model, temperature=0)
    return prompt | llm


def action_item_agent_node(state: MeetingState) -> dict[str, str]:
    """Extract action items and update only the action_items field."""

    action_item_agent = create_action_item_agent()
    response = action_item_agent.invoke({"summary": state["summary"]})

    return {"action_items": response.content}
