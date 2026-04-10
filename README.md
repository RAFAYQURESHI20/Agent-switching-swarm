# Agent Switching Swarm

[![Streamlit App](https://static.streamlit.io/badges/streamlit_badge_black_white.svg)](https://streamlit.io)

## 🎯 Overview

**Agent Switching Swarm** is a demo application showcasing **LangGraph Swarm** with dynamic agent handoff capabilities. Two specialized agents collaborate:

- **Alice**: Math expert (handles addition via `add` tool).
- **Bob**: English expert.

Agents intelligently transfer control using handoff tools:
- Alice can hand off to Bob.
- Bob can hand off to Alice for math tasks.

Powered by **Google Gemini** LLM, **LangChain**, and **LangGraph**.

Live demo interaction examples:
- Math: \"What's 5 + 7?\"
- Switch: \"I'd like to speak to Bob\"

## 🚀 Quick Start

### Prerequisites
- Python 3.9+
- Google Gemini API key (free tier available)

### Setup
1. Clone/download the repo:
   ```
   git clone <repo-url>
   cd agent-switching-swarm
   ```

2. Install dependencies:
   ```
   pip install -r requirements.txt
   ```

3. **Set your Gemini API key**:
   - Edit `app.py` and replace the hardcoded `API_KEY`:
     ```python
     API_KEY = "your-api-key-here"  # Get from https://aistudio.google.com/app/apikey
     ```
   - Or set environment variable `GOOGLE_API_KEY`.

### Run the App
```
streamlit run app.py
```

Open [http://localhost:8501](http://localhost:8501) in your browser.

**New Conversation**: Use sidebar button to reset.

## 🏗️ Architecture

```
Streamlit UI (app.py)
    ↓ invoke
LangGraph Swarm App (agent.py)
    ├── Agents: Alice (add tool, handoff→Bob)
    │           └── Bob (handoff→Alice)
    ├── LLM: Gemini 2.5 Flash
    ├── Memory: InMemorySaver (thread-based)
    └── Tools: add(a:int, b:int), handoffs
tools.py → add tool
```

### Key Components
- **create_app(api_key)**: Compiles swarm workflow.
- **create_agents(llm)**: Defines Alice/Bob with tools/system prompts.
- **Handoff Tools**: `create_handoff_tool(agent_name, description)` enables switching.
- **Thread Config**: Persistent conversations via `thread_id`.

## 📚 Dependencies
See [requirements.txt](requirements.txt):
```
streamlit
langchain-google-genai
langgraph
langchain
langchain-core
langgraph_swarm
```

## 🔍 Customization
- Add more agents/tools in `agent.py`.
- Change LLM/model in `create_app`.
- Extend UI in `app.py`.


