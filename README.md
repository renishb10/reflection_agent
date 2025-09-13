# Reflection Agent 🪞

This project implements a **Reflection Agent** using [LangGraph](https://github.com/langchain-ai/langgraph) and [LangChain](https://www.langchain.com/).  
The agent alternates between **generation** and **reflection** steps to iteratively improve responses.

## 🚀 Features

- **Generation Node** → Produces an AI reply from the conversation history.
- **Reflection Node** → Revises or critiques the response by adding a new `HumanMessage`.
- **Conditional Loop** → Iterates until a stopping condition (e.g., message length > 6).
- **Visualization** → Outputs a Mermaid diagram and ASCII graph of the workflow.

## 📂 Project Structure

- `main.py` → Runs the reflection agent with LangGraph.
- `chains.py` → Contains the `generate_chain` and `reflect_chain` definitions (customizable).

## 🛠️ Tech Stack

- [LangChain](https://www.langchain.com/)
- [LangGraph](https://github.com/langchain-ai/langgraph)
- Python 3.10+
- dotenv (for environment variables)

## ▶️ Usage

1. Clone this repo and install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

2. Run the reflection agent:

   ```bash
   python main.py
   ```

3. Example output:
   ```text
   Hello LangGraph
   [human] Make this tweet better: "@LangChainAI — the new Tool Calling feature...
   [ai] Improved tweet response...
   [human] Reflection critique...
   [ai] Final refined version...
   ```

## 📊 Graph Visualization

The agent graph can be visualized in **Mermaid**:

```mermaid
graph TD
    GENERATE -->|reflect| REFLECT
    REFLECT --> GENERATE
    GENERATE -->|end| END
```

## ⚡ Notes

- You can customize the reflection logic in `reflect_chain` (e.g., rewriting prompts, scoring answers).
- Useful for **self-correcting AI agents** in summarization, tweet rewriting, or creative tasks.

---

Made with ❤️ using LangGraph & LangChain
