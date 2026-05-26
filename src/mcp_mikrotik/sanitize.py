import re


def sanitize_command(cmd: str) -> str:
    """Sanitize a RouterOS CLI command string to prevent injection.

    Escapes dangerous characters:
    - Doubles double-quote characters (" -> "") inside the command.
      RouterOS interprets "" inside double-quoted strings as a literal quote.
    - Removes semicolons (;) to prevent multiple command execution.
    - Removes newlines (\n and \r) to prevent arbitrary line breaks.

    Args:
        cmd: The original command string with user-supplied values.

    Returns:
        Sanitized command string safe for execution.
    """
    # Escape double quotes by doubling them
    cmd = cmd.replace('"', '""')
    # Remove semicolons (command separator)
    cmd = cmd.replace(';', '')
    # Remove newlines and carriage returns
    cmd = cmd.replace('\n', '').replace('\r', '')
    return cmd
