from pathlib import Path

ROOT_FOLDER = Path(__file__).resolve().parent.parent.parent.parent
DATA_FOLDER = ROOT_FOLDER / "data"
CONFIG_FILE = DATA_FOLDER / "config.json"
PUSHES_FILE = DATA_FOLDER / "pushes.json"
SYSTEM_PROMPT_FILE = DATA_FOLDER / "system-prompt.md"
EOD_FOLDER = Path("C:/Dev/Bootcamp/end-of-day-reports")
TICKET_ENVIRONMENT_FOLDER = Path("C:/Dev/Projects/Sessions/Integral360PBB/Obsidian/Projects/Tickets")
