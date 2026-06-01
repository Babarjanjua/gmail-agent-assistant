from typing import Literal

from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langgraph.graph import StateGraph, START, END
from langgraph.prebuilt import ToolNode
from langgraph.checkpoint.memory import MemorySaver

from schemas import State, RouterSchema
from prompts import (
    TRIAGE_SYSTEM_PROMPT,
    TRIAGE_USER_PROMPT,
    AGENT_SYSTEM_PROMPT,
    DEFAULT_BACKGROUND,
    DEFAULT_TRIAGE_PREFERENCES,
)

from tools import (
    tavily_search_tool,
    gmail_search_tool,
    gmail_create_draft_tool,
    email_priority_tool,
    calculator_tool,
)

load_dotenv()

# -------------------------------------------------
# Tools
# -------------------------------------------------

tools = [
    tavily_search_tool,
    gmail_search_tool,
    gmail_create_draft_tool,
    email_priority_tool,
    calculator_tool,
]

tool_node = ToolNode(tools)

# -------------------------------------------------
# Models
# -------------------------------------------------

llm = ChatOpenAI(
    model="gpt-4o-mini",
    temperature=0
)

router_llm = llm.with_structured_output(RouterSchema)

llm_with_tools = llm.bind_tools(tools)


# -------------------------------------------------
# Node 1: Triage Router
# -------------------------------------------------

def triage_node(state: State):
    """
    Classifies the email/request as:
    - ignore
    - notify
    - respond
    """

    email_input = state.get("email_input")

    # If no structured email is provided, move directly to agent
    if not email_input:
        return {
            "classification_decision": "respond"
        }

    system_prompt = TRIAGE_SYSTEM_PROMPT.format(
        background=DEFAULT_BACKGROUND,
        triage_preferences=DEFAULT_TRIAGE_PREFERENCES
    )

    user_prompt = TRIAGE_USER_PROMPT.format(
        sender=email_input.get("from", "Unknown sender"),
        to=email_input.get("to", "Unknown recipient"),
        subject=email_input.get("subject", "No subject"),
        body=email_input.get("body", "")
    )

    result = router_llm.invoke(
        [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt},
        ]
    )

    return {
        "classification_decision": result.classification
    }


# -------------------------------------------------
# Conditional Edge: After Triage
# -------------------------------------------------

def route_after_triage(state: State) -> Literal["agent", "final_response"]:
    """
    Routes based on the classification decision.
    """

    decision = state.get("classification_decision")

    if decision == "ignore":
        return "final_response"

    if decision == "notify":
        return "final_response"

    return "agent"


# -------------------------------------------------
# Node 2: Agent
# -------------------------------------------------

def agent_node(state: State):
    """
    Main agent node.
    Decides whether tools are needed.
    """

    messages = state["messages"]

    response = llm_with_tools.invoke(
        [
            {"role": "system", "content": AGENT_SYSTEM_PROMPT}
        ] + messages
    )

    return {
        "messages": [response]
    }


# -------------------------------------------------
# Conditional Edge: Tools or Final
# -------------------------------------------------

def route_after_agent(state: State) -> Literal["tools", "final_response"]:
    """
    If the LLM requested tools, go to ToolNode.
    Otherwise, finish.
    """

    last_message = state["messages"][-1]

    if hasattr(last_message, "tool_calls") and last_message.tool_calls:
        return "tools"

    return "final_response"


# -------------------------------------------------
# Node 3: Final Response
# -------------------------------------------------

def final_response_node(state: State):
    """
    Creates final response based on current state.
    """

    decision = state.get("classification_decision")

    if decision == "ignore":
        final = "This email was classified as IGNORE. No response is needed."

    elif decision == "notify":
        final = "This email was classified as NOTIFY. It contains useful information but does not require a reply."

    else:
        last_message = state["messages"][-1]
        final = last_message.content

    return {
        "final_response": final
    }


# -------------------------------------------------
# Build Graph
# -------------------------------------------------

workflow = StateGraph(State)

workflow.add_node("triage", triage_node)
workflow.add_node("agent", agent_node)
workflow.add_node("tools", tool_node)
workflow.add_node("final_response", final_response_node)

workflow.add_edge(START, "triage")

workflow.add_conditional_edges(
    "triage",
    route_after_triage,
    {
        "agent": "agent",
        "final_response": "final_response",
    }
)

workflow.add_conditional_edges(
    "agent",
    route_after_agent,
    {
        "tools": "tools",
        "final_response": "final_response",
    }
)

workflow.add_edge("tools", "agent")
workflow.add_edge("final_response", END)

memory = MemorySaver()

graph = workflow.compile(
    checkpointer=memory
)