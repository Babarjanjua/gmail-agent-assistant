# Gmail Agent Assistant Workflow

User
 │
 ▼
Gradio Interface
 │
 ▼
LangGraph Workflow
 │
 ▼
Triage Node
 │
 ├── Ignore
 │      ▼
 │   Final Response
 │
 ├── Notify
 │      ▼
 │   Final Response
 │
 └── Respond
        │
        ▼
    Agent Node (GPT-4o-mini)
        │
        ▼
  Conditional Tool Routing
        │
        ├── Gmail Search Tool
        ├── Gmail Draft Tool
        ├── Tavily Search Tool
        ├── Email Priority Tool
        └── Calculator Tool
        │
        ▼
     Tool Results
        │
        ▼
     Agent Node
        │
        ▼
    Final Response
        │
        ▼
        End

MemorySaver Checkpointing
        ▲
        │
Conversation History
```
