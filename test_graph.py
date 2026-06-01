from graph import graph
from langchain_core.messages import HumanMessage


def run_test():
    config = {
        "configurable": {
            "thread_id": "demo-thread-1"
        }
    }

    result = graph.invoke(
        {
            "messages": [
                HumanMessage(
                    content="Search my Gmail for client meeting emails and draft a professional reply."
                )
            ],
            "email_input": {
                "id": "email_001",
                "from": "client@abc.com",
                "to": "babar@example.com",
                "subject": "Meeting request for website redesign",
                "body": "Hi Babar, can we schedule a meeting next week to discuss the website redesign proposal?"
            },
            "classification_decision": None,
            "final_response": None,
        },
        config=config
    )

    print("\nFINAL RESPONSE:")
    print(result.get("final_response"))

    print("\nFULL STATE KEYS:")
    print(result.keys())


if __name__ == "__main__":
    run_test()