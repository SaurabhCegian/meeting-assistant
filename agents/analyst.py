"""LLM-based agent node for creating a concise meeting summary.

In this beginner project, an "agent node" simply means a graph node that calls
an LLM. It still follows the same LangGraph node contract: receive state,
return the fields it owns.
"""

from langchain_core.prompts import ChatPromptTemplate
from langchain_openai import ChatOpenAI

from state import MeetingState


def create_meeting_analyst_agent(model: str = "gpt-4o-mini"):
    """Create a reusable LangChain chain for meeting summarization.

    ChatOpenAI reads OPENAI_API_KEY from the environment automatically. Keeping
    model construction in a function makes this agent easy to reuse or swap
    later when you experiment with other LLM providers.
    """

    prompt = ChatPromptTemplate.from_messages(
        [
            (
                "system",
                "You are a helpful meeting analyst. Summarize meetings clearly "
                "and concisely for a business audience. Preserve important "
                "tasks, owners, and deadlines when they appear in the meeting.",
            ),
            (
                "human",
                "Create a concise meeting summary from this transcript:\n\n"
                "{transcript}",
            ),
        ]
    )

    llm = ChatOpenAI(model=model, temperature=0)
    return prompt | llm


def meeting_analyst_agent_node(state: MeetingState) -> dict[str, str]:
    """Generate a meeting summary and update only the summary field."""

    analyst_agent = create_meeting_analyst_agent()
    response = analyst_agent.invoke({"transcript": state["transcript"]})

    return {"summary": response.content}
