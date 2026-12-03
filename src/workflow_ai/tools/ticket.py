from langchain.tools import tool

from ..core.models import FolderConfig


@tool
def scaffold_ticket_environment(ticket_number: int) -> str:
    """Scaffolds a new ticket environment"""
    
    folder_config = FolderConfig().load()
    
    