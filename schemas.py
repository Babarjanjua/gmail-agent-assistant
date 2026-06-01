from typing import Literal, Optional
from typing_extensions import TypedDict

from langgraph.graph import MessagesState
from pydantic import BaseModel, Field


class RouterSchema(BaseModel):
    """
    Structured output used by the triage router.

    The router classifies an incoming email into:
    - ignore
    - notify
    - respond
    """

    reasoning: str = Field(
        description="Reasoning behind the email classification."
    )

    classification: Literal["ignore", "notify", "respond"] = Field(
        description="Email routing decision."
    )


class State(MessagesState):
    """
    Main LangGraph state.

    MessagesState already includes:
    - messages

    We add email-specific fields.
    """

    email_input: Optional[dict]
    classification_decision: Optional[Literal["ignore", "notify", "respond"]]
    final_response: Optional[str]


class EmailData(TypedDict):
    """
    Email dictionary format used by the demo Gmail assistant.
    """

    id: str
    from_email: str
    to_email: str
    subject: str
    body: str


class UserPreferences(BaseModel):
    """
    Stores user communication preferences.
    """

    user_preferences: str = Field(
        description="Updated user preferences learned from conversation."
    )