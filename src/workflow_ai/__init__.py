from rich import print
from langchain_core.messages import HumanMessage

from . import tools
from .core import agent
from .core import models


def main() -> None:
    ollama_config = models.OllamaConfig().load()
    llm = agent.build_model(
        ollama_config=ollama_config,
        tools=tools.ALL_TOOLS
    )
    messages = []
    
    while True:
        print("[bold green]>[/bold green]", end=" ")

        user_message = input()
        
        if user_message.strip().lower() == "bye":
            break

        messages.append(HumanMessage(content=user_message))

        result = llm.invoke({"messages": messages})
        messages = result["messages"]
        latest_message = messages[-1].content
        
        print(f"[bold blue]>[/bold blue] [blue]{latest_message}[blue]")
