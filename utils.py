from typing import Any, List
import json


def format_email_markdown(email: dict) -> str:
    """
    Format an email dictionary into readable markdown.
    """

    return f"""
**From:** {email.get("from", "Unknown")}
**To:** {email.get("to", "Unknown")}
**Subject:** {email.get("subject", "No subject")}

{email.get("body", "")}
"""


def extract_tool_calls(messages: List[Any]) -> List[str]:
    """
    Extract tool call names from LangChain messages.
    """

    tool_names = []

    for message in messages:
        if hasattr(message, "tool_calls") and message.tool_calls:
            tool_names.extend(
                [tool_call["name"] for tool_call in message.tool_calls]
            )

    return tool_names


def pretty_json(data) -> str:
    """
    Convert dictionary/list/string JSON into readable text.
    """

    try:
        if isinstance(data, str):
            data = json.loads(data)

        return json.dumps(data, indent=2)

    except Exception:
        return str(data)


def build_demo_email(sender: str, to: str, subject: str, body: str) -> dict:
    """
    Build a demo email dictionary for the graph.
    """

    return {
        "id": "demo_email_001",
        "from": sender,
        "to": to,
        "subject": subject,
        "body": body
    }