"""Regular LangGraph node for reading the transcript file.

This is a regular node because it performs deterministic application work:
given a file path, read the text from disk and place it in state.
"""

from pathlib import Path

from state import MeetingState


def read_transcript_node(state: MeetingState) -> dict[str, str]:
    """Read the meeting transcript and update the transcript field.

    The node owns only the ``transcript`` field, so it returns only that field.
    LangGraph merges the returned dictionary into the existing state.
    """

    file_path = state["file_path"]
    transcript_path = Path(file_path)

    transcript = transcript_path.read_text(encoding="utf-8")

    return {"transcript": transcript}
