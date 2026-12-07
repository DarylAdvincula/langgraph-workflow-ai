# Workflow AI

A local AI-powered workflow assistant built with **Python, LangChain, LangGraph, and Ollama**. It provides a conversational interface that allows an LLM to interact with predefined tools to automate repetitive development and administrative workflows.

Currently, Workflow AI focuses on two areas:

- **End-of-Day (EOD) Reports** – Scaffold, review, and push daily work reports.
- **Ticket Management** – Scaffold and manage ticket-specific working environments, including Root Cause Analysis (RCA), Proof of Testing (POT), and progress notes.

## Features

### AI Assistant
- Local LLM integration through Ollama.
- Tool calling powered by LangChain.
- Conversation history maintained throughout the session.
- Configurable system prompt.
- Interactive terminal interface powered by Rich.

### End-of-Day Reports
- Automatically generate daily EOD report scaffolding.
- Retrieve today's EOD report.
- Track previously pushed reports.
- Push reports to a configured Git repository.
- Require confirmation when attempting to push before 5:00 PM.

### Ticket Management
- Automatically create ticket-specific working directories.
- Generate RCA and Proof of Testing templates.
- Generate ticket progress notes.
- Track deployment, pull request, and testing progress.
- Delete existing ticket environments with interactive confirmation.

## Tech Stack

| Technology | Purpose |
|---|---|
| Python | Primary programming language |
| Ollama | Local LLM runtime |
| LangChain | Agent and tool integration |
| LangGraph | Agent execution |
| Rich | Terminal UI and formatting |

## Project Structure

```text
workflow_ai/
├── core/
│   ├── __init__.py
│   ├── agent.py
│   ├── config.py
│   └── models.py
├── helpers/
│   ├── __init__.py
│   ├── config.py
│   └── tools.py
├── services/
│   ├── __init__.py
│   ├── eod.py
│   └── ticket.py
├── tools/
│   ├── __init__.py
│   ├── eod.py
│   └── ticket.py
├── __init__.py
└── ui.py
```

### Architecture

The project follows a modular structure that separates agent initialization, business logic, tool definitions, and presentation.

| Module | Responsibility |
|---|---|
| `core/` | LLM configuration, agent initialization, and application configuration |
| `helpers/` | Configuration loading and reusable utilities |
| `services/` | Business logic for EOD reports and ticket management |
| `tools/` | LangChain tool definitions exposed to the AI agent |
| `ui.py` | Terminal interface, user interaction, and output rendering |
| `__init__.py` | Application initialization and main conversation loop |

### Tool Execution Flow

```text
              User Input
                  |
                  v
          Terminal Interface
                  |
                  v
              AI Agent
                  |
                  v
          Tool Selection
                  |
          +-------+-------+
          |               |
          v               v
      EOD Tools       Ticket Tools
          |               |
          v               v
      EOD Service    Ticket Service
          |               |
          +-------+-------+
                  |
                  v
             Tool Result
                  |
                  v
              AI Agent
                  |
                  v
          Assistant Response
```

## Requirements

Before running the application, make sure you have:

- Python 3.10 or later.
- [Ollama](https://ollama.com/) installed and running.
- Git installed and accessible through your terminal.
- A locally available Ollama model that supports tool calling.

## Configuration

Workflow AI uses JSON configuration and a separate Markdown file for its system prompt.

The expected project layout includes:

```text
project-root/
├── data/
│   ├── config.json
│   ├── pushes.json
│   └── system-prompt.md
└── src/
    └── workflow_ai/
```

### 1. Application Configuration

Create `data/config.json`:

```json
{
    "ollama": {
        "model": "your-ollama-model",
        "temperature": 0.0,
        "reasoning": false
    },
    "folders": {
        "eod": "C:/path/to/eod-repository",
        "ticket_environment": "C:/path/to/ticket-environments"
    }
}
```

| Configuration | Description |
|---|---|
| `ollama.model` | Ollama model identifier |
| `ollama.temperature` | Model temperature |
| `ollama.reasoning` | Reasoning configuration passed to ChatOllama |
| `folders.eod` | Directory containing the EOD Git repository |
| `folders.ticket_environment` | Parent directory for ticket environments |

### 2. System Prompt

Create `data/system-prompt.md` and define the assistant's behavior, instructions, and available workflow context.

### 3. Push Tracking

Initialize `data/pushes.json`:

```json
[]
```

This file tracks EOD reports that have already been pushed.

## Installation

### 1. Clone the Repository

```bash
git clone <repository-url>
cd <repository-directory>
```

### 2. Install Dependencies

Install the required Python packages:

```bash
pip install langchain langchain-ollama langgraph rich
```

### 3. Pull an Ollama Model

For example:

```bash
ollama pull qwen3:4b
```

Make sure the selected model supports tool calling.

### 4. Configure the Application

Prepare the `data/` directory and its configuration files as described in the Configuration section.

## Available Assistant Commands

The terminal interface supports the following commands:

| Command | Description |
|---|---|
| `/help` | Display available commands |
| `/clear` | Clear the current conversation history |
| `bye` | Exit the application |
| `exit` | Exit the application |
| `quit` | Exit the application |
| `Ctrl + C` | Interrupt or exit the application |

## Available AI Tools

The assistant has access to the following tools:

### EOD Tools

| Tool | Description |
|---|---|
| `scaffold_end_of_day_report` | Generate today's EOD report template |
| `get_end_of_day_report_today` | Retrieve today's EOD report |
| `push_end_of_day_report` | Push today's report to its Git repository |

### Ticket Tools

| Tool | Description |
|---|---|
| `scaffold_ticket_environment` | Create a ticket environment with predefined documentation templates |
| `delete_ticket_environment` | Delete an existing ticket environment |

## Safety Considerations

Some tools perform operations that modify local files or interact with Git repositories.

- Ticket environment deletion requires explicit user confirmation.
- Pushing an EOD report can modify the configured Git repository.
- Keep configuration files and system prompts out of version control if they contain private information.
- Verify configured directories before allowing the assistant to execute filesystem operations.

## License

No license has been specified yet.