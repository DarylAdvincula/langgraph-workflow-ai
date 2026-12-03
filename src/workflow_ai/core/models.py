from pathlib import Path

from ..helpers.config import load_config, load_system_prompt


class OllamaConfig:
    def __init__(
        self,
        model: str = "",
        temperature: float = 0.0,
        reasoning: bool = False,
        system_prompt: str | None = None
    ):
        self.model = model
        self.temperature = temperature
        self.reasoning = reasoning
        self.system_prompt = system_prompt
    
    def load(self) -> "OllamaConfig":
        ollama_config = load_config().get("ollama")
        
        if not ollama_config:
            raise RuntimeError("Configuration Error: \"ollama\" is not configured.")
        
        self.model = ollama_config["model"]
        self.temperature = ollama_config["temperature"]
        self.reasoning = ollama_config["reasoning"]
        self.system_prompt = load_system_prompt()
        return self
    
    def to_dict(self) -> dict:
        return {
            "model": self.model,
            "temperature": self.temperature,
            "reasoning": self.reasoning,
            "system_prompt": self.system_prompt,
        }


class FolderConfig:
    def __init__(
        self,
        eod: Path | None = None,
        ticket_environment: Path | None = None
    ):
        self.eod = eod
        self.ticket_environment = ticket_environment
    
    def load(self) -> "FolderConfig":
        folder_config = load_config().get("folders")

        if not folder_config:
            raise RuntimeError("Configuration Error: \"folders\" is not configured.")

        required_configs = [
            "eod",
            "ticket_environment",
        ]
        
        for config in required_configs:
            if folder_config.get(config) is None:
                raise RuntimeError(f"Folder Configuration Error: \"folders.{config}\" is not configured.")

        self.eod = Path(folder_config["eod"])
        self.ticket_environment = Path(folder_config["ticket_environment"])
        return self
    
    def to_dict(self) -> dict:
        return {
            "eod": self.eod,
            "ticket_environment": self.ticket_environment,
        }
