from langchain_ollama import ChatOllama
from langchain.agents import create_agent
from langgraph.graph.state import CompiledStateGraph

from .models import OllamaConfig

def build_model(
    ollama_config: OllamaConfig,
    tools: list = []
) -> CompiledStateGraph:
    ollama_llm = ChatOllama(**ollama_config.to_dict())
    return create_agent(
        model=ollama_llm,
        tools=tools,
        system_prompt=ollama_config.system_prompt
    )