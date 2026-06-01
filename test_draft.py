from tools import gmail_create_draft_tool

result = gmail_create_draft_tool.invoke(
    {
        "recipient": "gcbabarjanjua1258@gmail.com",
        "subject": "LangGraph Draft Test",
        "body": "This is a test draft created by my Gmail Agent. It was not sent automatically."
    }
)

print(result)