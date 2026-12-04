from rich import print


def confirm(message: str | None = None) -> bool:
    message = message or "Confirm?"

    print(f"[bold orange1 on light_salmon1 ] > [/][orange1 on light_salmon1]{message} (y/n) [/]", end=" ")

    confirmation_response = input()
    
    if confirmation_response not in ["y", "n"]:
        return confirm(message)
    
    return confirmation_response.lower() == "y"