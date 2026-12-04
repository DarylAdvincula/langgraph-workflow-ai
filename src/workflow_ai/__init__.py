from langchain_core.messages import HumanMessage

from . import tools
from . import ui
from .core import agent
from .core import models

EXIT_COMMANDS = {"bye", "exit", "quit"}


def main() -> None:
    ollama_config = models.OllamaConfig().load()
    llm = agent.build_model(
        ollama_config=ollama_config,
        tools=tools.ALL_TOOLS,
    )
    messages = []

    ui.banner(getattr(ollama_config, "model", None))

    while True:
        try:
            user_message = ui.ask_user()
        except (KeyboardInterrupt, EOFError):
            break

        if not user_message:
            continue

        command = user_message.lower()

        if command in EXIT_COMMANDS:
            break
        if command == "/help":
            ui.help_text()
            continue
        if command == "/clear":
            messages = []
            ui.notice("Conversation cleared.")
            continue

        # Don't commit the message to history until the call succeeds,
        # so a failed request doesn't poison the conversation.
        try:
            with ui.thinking():
                result = llm.invoke(
                    {"messages": [*messages, HumanMessage(content=user_message)]}
                )
        except KeyboardInterrupt:
            ui.notice("Cancelled.")
            continue
        except Exception as e:
            ui.show_error(e)
            continue

        messages = result["messages"]
        ui.show_reply(messages[-1].content)

    ui.notice("Goodbye!")