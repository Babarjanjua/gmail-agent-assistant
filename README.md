# Gmail Agent Assistant using LangGraph

## Overview

Gmail Agent Assistant is an Agentic AI application built using LangChain, LangGraph, OpenAI, Gmail API, Tavily Search API, and Gradio.

The assistant can intelligently analyze emails, search Gmail inboxes, create email drafts, perform web research, prioritize messages, maintain conversation memory, and interact through a user-friendly web interface.

This project demonstrates modern AI agent architecture including tool usage, conditional routing, memory management, external API integration, and interactive user interfaces.

---

## Features

### Email Management

* Search Gmail inbox using natural language
* Retrieve email metadata and summaries
* Create Gmail drafts automatically
* Identify important emails

### Web Research

* Search the web using Tavily API
* Gather external information before drafting responses
* Research topics directly from user queries

### Email Prioritization

* Classify email urgency
* Detect deadlines and important requests
* Assist with inbox management

### AI Agent Capabilities

* Tool calling using LangChain
* Conditional routing using LangGraph
* Multi-turn conversations
* Memory and checkpointing support
* Context-aware responses

### Interactive UI

* Built using Gradio
* Real-time interaction
* Persistent conversation experience

---

## Technologies Used

### Frameworks

* LangChain
* LangGraph
* Gradio

### Models

* OpenAI GPT-4o-mini

### APIs

* Gmail API
* Tavily Search API

### Python Libraries

* google-api-python-client
* google-auth
* google-auth-oauthlib
* langchain-openai
* python-dotenv
* pydantic

---

## System Architecture

The application follows an agentic workflow built using LangGraph, external tools, memory checkpointing, and a Gradio interface.

### Workflow Diagram

![Workflow Diagram](assets/workflow_diagram.png)

### High-Level Flow

User Input
↓
Gradio Interface
↓
LangGraph Workflow
↓
Triage Router
↓
Agent Node
↓
Tool Selection
↓
Tool Execution
↓
Memory Checkpointing
↓
Final Response

---

## LangGraph Workflow

### State

The application uses a custom LangGraph State object containing:

* Messages
* Email Input
* Classification Decision
* Final Response

### Nodes

#### Triage Node

Classifies requests into:

* Ignore
* Notify
* Respond

#### Agent Node

Main reasoning component powered by GPT-4o-mini.

#### Tool Node

Executes external tools and returns observations.

#### Final Response Node

Generates the final user-facing response.

### Conditional Routing

The graph dynamically decides:

* Whether tools are required
* Which tool to execute
* Whether a response can be generated immediately

---

## Tools Implemented

### 1. Gmail Search Tool

External API Tool

Capabilities:

* Search inbox
* Filter by subject
* Filter by sender
* Search recent emails

Examples:

* newer_than:1d
* subject:meeting
* from:example@gmail.com

---

### 2. Gmail Draft Tool

External API Tool

Capabilities:

* Create Gmail drafts
* Prepare professional email responses
* Store drafts without sending automatically

---

### 3. Tavily Search Tool

External API Tool

Capabilities:

* Market research
* General web search
* Fact gathering

---

### 4. Email Priority Tool

Custom Python Tool

Capabilities:

* Detect urgent emails
* Identify deadlines
* Classify importance

---

### 5. Calculator Tool

Custom Python Tool

Capabilities:

* Safe mathematical calculations
* Expression evaluation using Python AST

---

## Memory Implementation

The project uses LangGraph MemorySaver checkpointing.

### Benefits

* Maintains conversation history
* Supports multi-turn interactions
* Stores user preferences
* Preserves context across requests

### Example

User:
"My name is Babar and I prefer concise email replies."

Later:

"What is my name and email preference?"

Assistant:
"Your name is Babar and you prefer concise email replies."

---

## Gmail Integration

The assistant integrates directly with Gmail through OAuth 2.0 authentication.

Capabilities:

* Gmail authentication
* Inbox search
* Email metadata retrieval
* Draft creation

Security measures:

* OAuth authentication
* Token-based access
* Credentials excluded from GitHub
* Draft-only email creation (no automatic sending)

---

## Running the Application

### 1. Clone Repository

```bash
git clone <repository-url>
cd gmail-agent-assistant
```

### 2. Create Virtual Environment

```bash
python -m venv .venv
```

### 3. Activate Environment

Windows:

```bash
.venv\Scripts\activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure Environment Variables

Create:

```env
.env
```

Add:

```env
OPENAI_API_KEY=your_openai_key
TAVILY_API_KEY=your_tavily_key
```

### 6. Add Gmail Credentials

Place:

```text
credentials.json
```

inside the project root directory.

### 7. Launch Application

```bash
python app.py
```

---

## Example Prompts

### Gmail Search

Search my Gmail for emails from the last day.

### Draft Email

Create a professional draft replying to a client requesting a project meeting.

### Research

Research the latest AI productivity trends.

### Email Priority

Is this email urgent?

### Memory

Remember that I prefer concise email responses.

---

## Challenges Faced

* Gmail OAuth configuration
* LangGraph state management
* Tool integration and routing
* Managing conversation memory
* External API authentication
* Multi-tool agent orchestration

---

## Future Improvements

* Real email sending with approval workflow
* Multi-agent architecture
* Calendar integration
* Meeting scheduling assistant
* RAG-powered email knowledge base
* LangSmith tracing and observability
* Deployment on Hugging Face Spaces
* Streaming responses

---

## Author

Babar Janjua

Built as part of an Agentic AI and LangGraph learning project demonstrating practical AI agent development with real-world integrations.
