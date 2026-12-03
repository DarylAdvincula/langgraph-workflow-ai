from langchain.tools import tool

from ..core.models import FolderConfig
from ..services import ticket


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
    return f"Details (always present to the user, do not alter the formatting):\n{ticket_environment_details}"
    

TOOLS = [
    scaffold_ticket_environment,
]