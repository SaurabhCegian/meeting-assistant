"""Command-line entry point for the Meeting Assistant project.

Run this file to execute the graph. The initial state contains only the
transcript file path. Every other field is added by a node in the workflow.
"""

from dotenv import load_dotenv

from graph import build_graph


def main() -> None:
    """Run the Meeting Assistant workflow from start to finish."""

    # Load environment variables from a local .env file if one exists.
    # ChatOpenAI will read OPENAI_API_KEY from the environment.
    load_dotenv()

    app = build_graph()

    initial_state = {
        "file_path": "data/meeting.txt",
    }

    final_state = app.invoke(initial_state)

    print("Meeting Assistant finished.")
    print(f"Report saved to: {final_state['report_path']}")


if __name__ == "__main__":
    main()
