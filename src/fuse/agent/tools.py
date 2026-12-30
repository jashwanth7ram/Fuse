from datetime import datetime
from zoneinfo import ZoneInfo, ZoneInfoNotFoundError

from langchain_core.tools import tool


@tool
def add_numbers(a: int, b: int) -> int:
    """Add two integer numbers and return their sum."""
    return a + b


@tool
def get_current_time(timezone: str = "UTC") -> str:
    """Get the current time in the specified IANA timezone."""
    try:
        return datetime.now(ZoneInfo(timezone)).isoformat()
    except ZoneInfoNotFoundError:
        return f"Invalid timezone: {timezone}"


TOOLS = [
    add_numbers,
    get_current_time
]