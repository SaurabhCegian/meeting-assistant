"""Regular LangGraph node for saving the final markdown report.

This node is deterministic: it formats the summary and action items into a
markdown file and writes the file to disk.
"""

from pathlib import Path

from state import MeetingState


REPORT_PATH = Path("reports") / "summary.md"


def save_report_node(state: MeetingState) -> dict[str, str]:
    """Create the final markdown report and save it to reports/summary.md."""

    summary = state["summary"]
    action_items = state["action_items"]

    report = f"""# Meeting Summary

{summary}

# Action Items

{action_items}
"""

    REPORT_PATH.parent.mkdir(parents=True, exist_ok=True)
    REPORT_PATH.write_text(report, encoding="utf-8")

    return {"report_path": str(REPORT_PATH)}
