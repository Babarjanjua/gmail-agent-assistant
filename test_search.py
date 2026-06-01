from tools import gmail_search_tool

result = gmail_search_tool.invoke(
    {
        "query": "newer_than:1d",
        "max_results": 2
    }
)

print(result)