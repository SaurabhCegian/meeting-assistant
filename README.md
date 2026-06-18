# Meeting Assistant

Meeting Assistant is a beginner-friendly LangGraph project that reads a meeting
transcript, summarizes the meeting, extracts action items, and saves a markdown
report.

The goal is to learn the basics of:

- State management
- Regular nodes
- Agent nodes
- Linear graph execution with `START` and `END`

This project intentionally does not include advanced LangGraph concepts such as
conditional routing, loops, supervisors, memory, checkpointing, reflection, or
human-in-the-loop workflows.

## Project Structure

```text
meeting_assistant/
├── app.py
├── graph.py
├── state.py
├── agents/
│   ├── analyst.py
│   └── action_item.py
├── nodes/
│   ├── read_node.py
│   └── save_node.py
├── data/
│   └── meeting.txt
├── reports/
├── requirements.txt
└── README.md
```

## Why Each File Exists

`app.py` is the command-line entry point. It creates the initial state and runs
the graph.

`graph.py` defines the LangGraph `StateGraph`, adds each node, and connects the
nodes in a simple linear order.

`state.py` defines `MeetingState`, the `TypedDict` that describes the data
passed through the workflow.

`agents/analyst.py` contains the LLM-based meeting analyst agent node. It reads
the transcript from state and writes the summary back to state.

`agents/action_item.py` contains the LLM-based action item agent node. It reads
the summary from state and writes action items back to state.

`nodes/read_node.py` contains a regular node that reads the transcript file.

`nodes/save_node.py` contains a regular node that creates and saves the final
markdown report.

`data/meeting.txt` is a sample meeting transcript.

`reports/` is where the generated report is saved.

## Architecture

The workflow is intentionally simple:

```text
START
  -> Read Transcript Node
  -> Meeting Analyst Agent
  -> Action Item Agent
  -> Save Report Node
END
```

There is no conditional routing and no loop. Every run follows the same path.

## State Flow

LangGraph passes one shared state object through the workflow. Each node receives
the current state and returns only the fields it owns.

Initial state:

```json
{
  "file_path": "data/meeting.txt"
}
```

After the read node:

```json
{
  "file_path": "data/meeting.txt",
  "transcript": "..."
}
```

After the meeting analyst agent:

```json
{
  "file_path": "data/meeting.txt",
  "transcript": "...",
  "summary": "..."
}
```

After the action item agent:

```json
{
  "file_path": "data/meeting.txt",
  "transcript": "...",
  "summary": "...",
  "action_items": "..."
}
```

After the save report node:

```json
{
  "file_path": "data/meeting.txt",
  "transcript": "...",
  "summary": "...",
  "action_items": "...",
  "report_path": "reports/summary.md"
}
```

## Node Responsibilities

### Read Transcript Node

Type: regular node

Reads the transcript from `data/meeting.txt` and returns:

```python
{"transcript": transcript}
```

### Meeting Analyst Agent

Type: agent node

Calls an LLM through LangChain, creates a concise meeting summary, and returns:

```python
{"summary": response.content}
```

### Action Item Agent

Type: agent node

Calls an LLM through LangChain, extracts tasks, owners, and deadlines, and
returns:

```python
{"action_items": response.content}
```

### Save Report Node

Type: regular node

Formats the summary and action items into markdown, saves the file to
`reports/summary.md`, and returns:

```python
{"report_path": "reports/summary.md"}
```

## Regular Nodes vs Agent Nodes

A regular node performs deterministic application work. In this project, reading
a file and saving a report are regular nodes.

An agent node calls an LLM. In this project, generating the meeting summary and
extracting action items are agent nodes.

Both regular nodes and agent nodes follow the same LangGraph pattern:

1. Receive the current state.
2. Do one focused job.
3. Return only the fields they update.

## How to Run

Create and activate a virtual environment:

```bash
cd meeting_assistant
python -m venv .venv
.venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Set your OpenAI API key:

```bash
set OPENAI_API_KEY=your_api_key_here
```

On macOS or Linux, use:

```bash
export OPENAI_API_KEY=your_api_key_here
```

Run the project:

```bash
python app.py
```

The final report will be saved to:

```text
reports/summary.md
```
