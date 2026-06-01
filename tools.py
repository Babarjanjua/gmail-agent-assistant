import ast
import base64
import json
import operator
import os
from email.message import EmailMessage

from dotenv import load_dotenv
from langchain_core.tools import tool
from tavily import TavilyClient

from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build


load_dotenv()

# Gmail scopes:
# gmail.readonly = search/read inbox
# gmail.compose = create drafts
SCOPES = [
    "https://www.googleapis.com/auth/gmail.readonly",
    "https://www.googleapis.com/auth/gmail.compose",
]


# -------------------------------------------------
# Gmail Auth Helper
# -------------------------------------------------

def get_gmail_service():
    """
    Authenticate with Gmail API and return Gmail service object.

    First run opens browser for OAuth consent.
    Creates token.json after successful login.
    """

    creds = None

    if os.path.exists("token.json"):
        creds = Credentials.from_authorized_user_file(
            "token.json",
            SCOPES
        )

    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())

        else:
            if not os.path.exists("credentials.json"):
                raise FileNotFoundError(
                    "credentials.json not found. Download OAuth Desktop credentials "
                    "from Google Cloud Console and place it in project root."
                )

            flow = InstalledAppFlow.from_client_secrets_file(
                "credentials.json",
                SCOPES
            )

            creds = flow.run_local_server(
                port=0
            )

        with open("token.json", "w") as token:
            token.write(creds.to_json())

    service = build(
        "gmail",
        "v1",
        credentials=creds
    )

    return service


# -------------------------------------------------
# Tavily Search Tool - External API Tool #1
# -------------------------------------------------

@tool
def tavily_search_tool(query: str) -> str:
    """
    Search the web using Tavily for external research.
    """

    api_key = os.getenv("TAVILY_API_KEY")

    if not api_key:
        return json.dumps({
            "error": "TAVILY_API_KEY not found."
        })

    client = TavilyClient(api_key=api_key)

    results = client.search(
        query=query,
        max_results=3
    )

    return json.dumps(results)


# -------------------------------------------------
# Gmail Search Tool - External API Tool #2
# -------------------------------------------------

@tool
def gmail_search_tool(query: str, max_results: int = 5) -> str:
    """
    Search real Gmail messages using Gmail API.

    Example queries:
    - from:client@example.com
    - subject:meeting
    - newer_than:7d
    - client meeting
    """

    try:
        service = get_gmail_service()

        response = service.users().messages().list(
            userId="me",
            q=query,
            maxResults=max_results
        ).execute()

        messages = response.get("messages", [])

        results = []

        for message in messages:
            msg = service.users().messages().get(
                userId="me",
                id=message["id"],
                format="metadata",
                metadataHeaders=[
                    "From",
                    "To",
                    "Subject",
                    "Date"
                ]
            ).execute()

            headers = msg.get("payload", {}).get("headers", [])

            header_dict = {
                header["name"]: header["value"]
                for header in headers
            }

            results.append({
                "id": msg.get("id"),
                "thread_id": msg.get("threadId"),
                "from": header_dict.get("From", ""),
                "to": header_dict.get("To", ""),
                "subject": header_dict.get("Subject", ""),
                "date": header_dict.get("Date", ""),
                "snippet": msg.get("snippet", "")
            })

        return json.dumps({
            "query": query,
            "count": len(results),
            "results": results
        })

    except Exception as e:
        return json.dumps({
            "error": str(e)
        })


# -------------------------------------------------
# Gmail Draft Tool - External API Tool #3
# -------------------------------------------------

@tool
def gmail_create_draft_tool(
    recipient: str,
    subject: str,
    body: str
) -> str:
    """
    Create a real Gmail draft.

    This does NOT send the email.
    It only creates a draft in Gmail.
    """

    try:
        service = get_gmail_service()

        message = EmailMessage()
        message.set_content(body)

        message["To"] = recipient
        message["Subject"] = subject

        encoded_message = base64.urlsafe_b64encode(
            message.as_bytes()
        ).decode()

        create_message = {
            "message": {
                "raw": encoded_message
            }
        }

        draft = service.users().drafts().create(
            userId="me",
            body=create_message
        ).execute()

        return json.dumps({
            "status": "draft_created",
            "draft_id": draft.get("id"),
            "recipient": recipient,
            "subject": subject
        })

    except Exception as e:
        return json.dumps({
            "error": str(e)
        })


# -------------------------------------------------
# Email Priority Tool - Custom Python Tool
# -------------------------------------------------

@tool
def email_priority_tool(email_text: str) -> str:
    """
    Custom Python tool to classify email priority.
    """

    urgent_keywords = [
        "urgent",
        "asap",
        "immediately",
        "deadline",
        "meeting",
        "today",
        "tomorrow",
        "client",
        "issue",
        "blocked"
    ]

    score = 0
    matched_keywords = []

    for word in urgent_keywords:
        if word.lower() in email_text.lower():
            score += 1
            matched_keywords.append(word)

    if score >= 3:
        priority = "high"
    elif score >= 1:
        priority = "medium"
    else:
        priority = "low"

    return json.dumps({
        "priority": priority,
        "score": score,
        "matched_keywords": matched_keywords
    })


# -------------------------------------------------
# Safe Calculator Tool - Custom Python Tool
# -------------------------------------------------

allowed_operators = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
    ast.Pow: operator.pow,
    ast.USub: operator.neg,
}


def eval_expr(node):
    if isinstance(node, ast.Constant) and isinstance(node.value, (int, float)):
        return node.value

    if isinstance(node, ast.BinOp):
        return allowed_operators[type(node.op)](
            eval_expr(node.left),
            eval_expr(node.right)
        )

    if isinstance(node, ast.UnaryOp):
        return allowed_operators[type(node.op)](
            eval_expr(node.operand)
        )

    raise TypeError("Unsupported expression")


@tool
def calculator_tool(expression: str) -> str:
    """
    Safe calculator tool.
    """

    try:
        parsed = ast.parse(
            expression,
            mode="eval"
        )

        result = eval_expr(parsed.body)

        return json.dumps({
            "expression": expression,
            "result": result
        })

    except Exception as e:
        return json.dumps({
            "error": str(e)
        })