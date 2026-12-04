import os
import shutil

from datetime import datetime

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


def get_existing_ticket_environment_name(
    folder_config: FolderConfig,
    ticket_number: str
) -> str:
    ticket_environments = os.listdir(folder_config.ticket_environment)
    
    for ticket_environment in ticket_environments:
        if ticket_number in ticket_environment:
            return ticket_environment


def ticket_environment_exists(
    folder_config: FolderConfig,
    ticket_number: str
) -> str:
    ticket_environments = os.listdir(folder_config.ticket_environment)
    return any(ticket_number in environment_name for environment_name in ticket_environments)


def scaffold_rca_and_proof_of_testing(ticket_number: str) -> str:
    formatted_date = datetime.now().strftime("%Y/%m/%d")
    scaffolding = f"""**Date:** {formatted_date}

**User Story:** #{ticket_number}

**Module:**
`Module01 Name > Submodule name`, `Module Name0* > Submodule name`

**Issue:**
...Issue

**Root Cause:**
- Root cause sentence 01.
- Root cause sentence 0*.

**Resolution:**
- Resolution sentence 01
- Resolution sentence 0*

**Test Case and Result:**
Playwright specs under `tests/e2e/specs`:

- `usxxx01-ir01-ir0*.spec.ts`: x of x passed.
- `usxxx02-ir01-ir0*.spec.ts`: x of x passed.

**Deployment:**
Web: Deployment specifications for web.
Database: Deployment specifications for database.

**List of files:**
- File_01.*
- File_0*.*

**Proof of testing:**
✅ **Proof_01:** proof specification.
proof_01_screenshot.png

✅ **Proof_0*:** proof specification.
proof_0*_screenshot.png"""
    return scaffolding


def scaffold_notes(
    ticket_number: str,
    user_story_status: str | None = "In-progress",
    is_web_pushed: bool = False,
    is_database_pushed: bool = False,
    is_pull_request_created: bool = False,
    is_pull_request_announced: bool = False,
    is_rca_and_pot_completed: bool = False
) -> str:
    scaffolding = f"""Ticket {ticket_number}

**Status**
User Story: {user_story_status}
Pushed Web: {is_web_pushed}
Pushed Database: {is_database_pushed}
Created Pull Request: {is_pull_request_created}
Announced Pull Request: {is_pull_request_announced}
RCA and POT Done: {is_rca_and_pot_completed}

Note 0*
"""
    return scaffolding


def create_ticket_environment(
    folder_config: FolderConfig,
    ticket_number: str,
    user_story_status: str | None = "In-progress",
    is_web_pushed: bool = False,
    is_database_pushed: bool = False,
    is_pull_request_created: bool = False,
    is_pull_request_announced: bool = False,
    is_rca_and_pot_completed: bool = False,
) -> None:
    if ticket_environment_exists(folder_config, ticket_number):
        return "Ticket environment exists already."
    
    ticket_environment_name = get_ticket_environment_name(folder_config, ticket_number)
    ticket_environment_folder = folder_config.ticket_environment / ticket_environment_name
    
    ticket_environment_folder.mkdir(parents=True, exist_ok=True)
    
    scaffolded_rca_and_pot = scaffold_rca_and_proof_of_testing(ticket_number)
    scaffolded_notes = scaffold_notes(
        ticket_number,
        user_story_status,
        is_web_pushed,
        is_database_pushed,
        is_pull_request_created,
        is_pull_request_announced,
        is_rca_and_pot_completed
    )
    
    with open(ticket_environment_folder / "proof-of-testing.md", "w", encoding="utf-8") as scaffolded_rca_and_pot_file:
        scaffolded_rca_and_pot_file.write(scaffolded_rca_and_pot)
    
    with open(ticket_environment_folder / "notes.md", "w", encoding="utf-8") as scaffolded_notes_file:
        scaffolded_notes_file.write(scaffolded_notes)
    
    return f"Scaffolded RCA and POT\n{scaffolded_rca_and_pot}\nScaffolded Notes\n{scaffolded_notes}"


def delete_ticket_environment(
    folder_config: FolderConfig,
    ticket_number: str
) -> str:
    ticket_environment_name = get_existing_ticket_environment_name(folder_config, ticket_number)
    ticket_environment_folder = folder_config.ticket_environment / ticket_environment_name
    
    shutil.rmtree(ticket_environment_folder)
    return f"Deleted ticket environment \"{ticket_environment_name}\""
