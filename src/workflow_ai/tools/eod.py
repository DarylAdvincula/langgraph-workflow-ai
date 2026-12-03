from langchain.tools import tool

from ..services import eod
from ..helpers import tools
from ..core.models import FolderConfig


@tool
def scaffold_end_of_day_report(
    is_handling_ticket: bool = False,
    ticket_number: str | None = None
) -> str:
    """Scaffolds today's end of day report

    Args:
        ticket_number: Optional user id provided by the user. Defaults to None.
        is_handling_ticket: Whether the user still handles tickets even if they're in bootcamp. Defaults to False.
    """
    
    folder_config = FolderConfig().load()
    eod_filename = eod.get_eod_filename()
    
    if eod.eod_today_exists(folder_config, eod_filename):
        return "EOD Report exists already."

    eod_report_details = eod.create_scaffolding(folder_config, eod_filename, is_handling_ticket, ticket_number)
    return (
        f"EOD Report has been scaffolded as {eod_filename}.\n"
        f"Details (always present to the user, do not alter the formatting):\n{eod_report_details}"
    )


@tool
def get_end_of_day_report_today() -> str:
    """Get today's end of day report's details"""

    folder_config = FolderConfig().load()
    eod_filename = eod.get_eod_filename()
    
    if not eod.eod_today_exists(folder_config, eod_filename):
        return "Today's end of day report is not yet scaffolded."
    
    eod_report_details = eod.get_eod_today(folder_config, eod_filename)
    return f"Details (always present to the user, do not alter the formatting):\n{eod_report_details}"


@tool
def push_end_of_day_report() -> str:
    """Pushes today's end of day report to the github repository"""
    
    folder_config = FolderConfig().load()
    eod_filename = eod.get_eod_filename()

    if not eod.eod_today_exists(folder_config, eod_filename):
        return "Unable to push. Today's end of day report is not yet scaffolded."
    
    if eod.eod_today_pushed(eod_filename):
        return "Today's end of day report is already pushed."
    
    if not eod.can_push_now():
        if not tools.confirm("It's not yet past 5:00 PM. Confirm push?"):
            return "Push attempt was cancelled."
    
    eod.perform_push(folder_config, eod_filename)
    return "End of day report has been pushed"


TOOLS = [
    scaffold_end_of_day_report,
    get_end_of_day_report_today,
    push_end_of_day_report,
]
