import os

from ..core.models import FolderConfig


def get_ticket_environment_name(
    folder_config: FolderConfig,
    ticket_number: str
) -> str:
    ticket_environments = os.listdir(folder_config.ticket_environment)
    environment_count = len(ticket_environments)
    ticket_count_segment = str(environment_count + 1).rjust(6, "0")
    formatted_ticket_environment_name = f"{ticket_count_segment}-{ticket_number}"
    return formatted_ticket_environment_name
    

def ticket_environment_exists(
    folder_config: FolderConfig,
    ticket_number: str
) -> str:
    ticket_environments = os.listdir(folder_config.ticket_environment)
    return any(ticket_number in environment_name for environment_name in ticket_environments)


def create_ticket_environment(
    folder_config: FolderConfig,
    ticket_number: str
) -> None:
    if ticket_environment_exists(folder_config, ticket_number):
        return "Ticket environment exists already."
    
    