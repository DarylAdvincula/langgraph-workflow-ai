from rich import print


def confirm(message: str | None = None) -> bool:
    message = message or "Confirm?"

    print(f"[bold bright_black]> {message} (y/n)[/bold bright_black]", end=" ")

    confirmation_response = input()
    
    if confirmation_response not in ["y", "n"]:
        return confirm(message)
    
    return confirmation_response.lower() == "y"