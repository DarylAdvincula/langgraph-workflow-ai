import json
import subprocess

from datetime import datetime

from ..core import config
from ..core.models import FolderConfig


def get_eod_filename() -> str:
    formatted_date = datetime.now().strftime("%b_%d_%Y_%a")
    formatted_filename = f"{formatted_date}.txt"
    return formatted_filename


def eod_today_exists(folder_config: FolderConfig, file_name: str) -> bool:
    eod_file = folder_config.eod / file_name
    return eod_file.exists()


def can_push_now() -> bool:
    return datetime.now().hour >= 17


def create_scaffolding(
    folder_config: FolderConfig,
    file_name: str, 
    is_handling_ticket: bool = False, 
    ticket_number: str | None = None
) -> str:
    scaffolding = ""
    
    if datetime.now().strftime("%a") in ["Mon", "Tue"]:
        training_text = "Training: Course Module x - x"
        deployment_text = f"Deployment: Handled Ticket {ticket_number or 'x'}"
        scaffolding = (
            f"08:30 AM - 10:00 AM | {deployment_text if is_handling_ticket else training_text}\n"
            f"10:15 AM - 12:00 PM | {deployment_text if is_handling_ticket else training_text}\n"
            f"01:00 PM - 03:00 PM | {deployment_text if is_handling_ticket else training_text}\n"
            f"03:15 PM - 05:30 PM | {deployment_text if is_handling_ticket else training_text}\n"
        )
    else:
        scaffolding = (
            f"08:30 AM - 10:00 AM | Deployment: Handled Ticket {ticket_number or 'x'}\n"
            f"10:15 AM - 12:00 PM | Deployment: Handled Ticket {ticket_number or 'x'}\n"
            f"01:00 PM - 03:00 PM | Deployment: Handled Ticket {ticket_number or 'x'}\n"
            f"03:15 PM - 05:30 PM | Deployment: Handled Ticket {ticket_number or 'x'}\n"
        )
    
    with open(folder_config.eod / file_name, "w") as eod_scaffolding:
        eod_scaffolding.write(scaffolding)
        return scaffolding


def get_pushes() -> list[str]:
    with open(config.PUSHES_FILE) as pushes_file:
        return json.load(pushes_file)


def get_current_day(folder_config: FolderConfig) -> str:
    command = ["git", "log", "--oneline", "-n", "1"]
    latest_commit = subprocess.run(
        command, 
        cwd=folder_config.eod,
        capture_output=True, 
        text=True, 
        shell=False
    )
    previous_day = latest_commit.stdout.replace("\n", "").split(" ")[1].replace("day-", "")
    current_day = "day-" + str(int(previous_day) + 1).rjust(3, "0")
    return current_day


def add_push(file_name: str) -> None:
    pushes = get_pushes()

    pushes.append(file_name)

    with open(config.PUSHES_FILE, "w") as old_pushes:
        json.dump(pushes, old_pushes, indent=4)


def eod_today_pushed(file_name: str) -> bool:
    return file_name in get_pushes()


def get_eod_today(folder_config: FolderConfig, file_name: str) -> str:
    with open(folder_config.eod / file_name) as eod_today_file:
        details = eod_today_file.read()
    
    is_pushed = eod_today_pushed(file_name)
    return f"Pushed: {is_pushed}\n{details}"


def perform_push(
    folder_config: FolderConfig, 
    file_name: str
) -> None:
    current_day = get_current_day(folder_config)
    commands = [
        ["git", "add", "."],
        ["git", "commit", "-m", current_day],
        ["git", "push"],
    ]

    for command in commands:
        subprocess.run(
            command, 
            cwd=folder_config.eod,
            capture_output=False, 
            text=True, 
            shell=False
        )
    
    add_push(file_name)
    