import gradio as gr
from langchain_core.messages import HumanMessage

from graph import graph


def chat_with_agent(message, history):
    """
    Gradio chat function.

    Each session uses the same thread_id so LangGraph memory/checkpointing
    can preserve the conversation.
    """

    config = {
        "configurable": {
            "thread_id": "gradio-session-1"
        }
    }

    result = graph.invoke(
        {
            "messages": [
                HumanMessage(content=message)
            ],
            "email_input": None,
            "classification_decision": None,
            "final_response": None,
        },
        config=config
    )

    return result.get("final_response", "No response generated.")


demo = gr.ChatInterface(
    fn=chat_with_agent,
    title="Agentic Gmail Productivity Assistant",
    description="""
A LangGraph-powered Gmail assistant that can classify emails, search Gmail,
draft replies, use web research, analyze email priority, and maintain memory.
""",
    examples=[
        "Search my Gmail for client meeting emails.",
        "Draft a professional reply to a client asking for a meeting next week.",
        "Research latest AI email productivity trends and summarize them.",
        "Is this email urgent: We need your response before the deadline tomorrow.",
        "What did I ask you previously?"
    ],
)


if __name__ == "__main__":
    demo.launch()