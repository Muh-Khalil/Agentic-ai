# 🕸️ LangGraph Agentic Workflows

This directory is dedicated to **LangGraph** — a framework designed for orchestrating stateful, multi-agent, and cyclic workflows with Large Language Models.

---

## 💡 Why LangGraph?

Traditional LLM chains (like linear LCEL pipelines) are directed acyclic graphs (DAGs) that execute sequentially. However, real-world agentic systems require:
- **Loops & Cycles**: Iterating on code or text until evaluation passes.
- **State Persistence**: Maintaining memory and intermediate states across steps.
- **Human-in-the-Loop**: Pausing execution to request confirmation or manual input.
- **Multi-Agent Coordination**: Handing off tasks between specialized agents.

LangGraph provides fine-grained control to build these complex architectures using nodes, edges, and state schemas.

---

## 📂 Subprojects

| Project | Description | Key Focus |
|---|---|---|
| **[Basic-workflow](./Basic-workflow)** | Fundamental state graph mechanics: `StateGraph`, `TypedDict`, nodes, edges, `START`/`END`, and graph execution. | State Machine, Nodes & Edges, Graph Compilation |

---

## 🛠️ Core Primitives

- **`State`**: Structured schema (`TypedDict` or Pydantic) that tracks data flowing through nodes.
- **`Nodes`**: Python functions that process state and return updates.
- **`Edges`**: Direct transitions between nodes.
- **`Conditional Edges`**: Dynamic routing based on model outputs or conditions.
- **`START / END`**: Defined entry and termination points of the graph.

---

## 🚀 Getting Started

Explore the workflows in each subfolder:

```bash
cd "Langgraph/Basic-workflow"
pip install langgraph ipykernel
# Open app.ipynb in your Jupyter environment
```
