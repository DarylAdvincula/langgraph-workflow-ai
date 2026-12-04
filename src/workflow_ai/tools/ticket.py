from langchain.tools import tool

from ..helpers import tools
from ..services import ticket
from ..core.models import FolderConfig


@tool
def scaffold_ticket_environment(
    ticket_number: str,
    user_story_status: str | None = "In-progress",
    is_web_pushed: bool = False,
    is_database_pushed: bool = False,
    is_pull_request_created: bool = False,
    is_pull_request_announced: bool = False,
    is_rca_and_pot_completed: bool = False
) -> str:
    """Scaffolds a new ticket environment

    Args:
        ticket_number: The ticket number to be provided by the user.
        user_story_status: Optional. Defaults to "In-progress".
        is_web_pushed: Optional. Defaults to False.
        is_database_pushed: Optional. Defaults to False.
        is_pull_request_created: Optional. Defaults to False.
        is_pull_request_announced: Optional. Defaults to False.
        is_rca_and_pot_completed: Optional. Defaults to False.
    """
    
    folder_config = FolderConfig().load()
    ticket_environment_details =  ticket.create_ticket_environment(
        folder_config,
        ticket_number,
        user_story_status,
        is_web_pushed,
        is_database_pushed,
        is_pull_request_created,
        is_pull_request_announced,
        is_rca_and_pot_completed
    )
    return f"Details:\n{ticket_environment_details}"


@tool
def delete_ticket_environment(ticket_number: str) -> str:
    """Delete a ticket environment"""
    
    folder_config = FolderConfig().load()
    
    if not ticket.ticket_environment_exists(folder_config, ticket_number):
        return f"Ticket environment for ticket {ticket_number} exists already."

    if not tools.confirm(f"Delete ticket {ticket_number}'s environment?"):
        return f"Delete attempt was cancelled."
    
    ticket_environment_details = ticket.delete_ticket_environment(folder_config, ticket_number)
    return f"Details:\n{ticket_environment_details}"

TOOLS = [
    scaffold_ticket_environment,
    delete_ticket_environment,
]