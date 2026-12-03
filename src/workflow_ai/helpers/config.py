from json import load

from ..core.config import CONFIG_FILE, SYSTEM_PROMPT_FILE


def load_config() -> dict:
    with open(CONFIG_FILE) as config_file:
        return load(config_file)


def load_system_prompt() -> str:
    with open(SYSTEM_PROMPT_FILE) as system_prompt_file:
        return system_prompt_file.read()


