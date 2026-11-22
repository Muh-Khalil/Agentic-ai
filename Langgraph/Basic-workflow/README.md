# 🕸️ LangGraph: Basic Workflow & State Machine

An introductory hands-on notebook exploring **LangGraph**, the framework for building stateful, multi-actor, and cyclical applications with LLMs.

---

## 🌟 Overview

Unlike linear LLM pipelines (chains), **LangGraph** models agentic processes as **graphs**. It enables cycles, state transitions, conditional branching, and multi-step decision loops.

This project walks through the core fundamentals of graph construction using a clean, step-by-step state machine simulation.

---

## 🔑 Core Concepts Covered

1. **State Definition (`TypedDict`)**:
   - Defining a centralized state schema that passes data and context between nodes.
   ```python
   from typing_extensions import TypedDict

   class State(TypedDict):
       graph_info: str
   ```

2. **Graph Nodes (`graph.add_node`)**:
   - Functions that receive the current state, perform operations, and return updated state fields.
   - Example nodes: `wake_up`, `go_school`, `stay_home`, `go_bazar`, `start_play`, etc.

3. **Edges & Transitions (`graph.add_edge`)**:
   - Defining connections between nodes, including standard edges, entry points (`START`), and exit points (`END`).
   ```python
   graph.add_edge(START, "wake_up")
   graph.add_edge("stay_home", "start_play")
   graph.add_edge("circket_play", END)
   ```

4. **Compilation (`graph.compile`)**:
   - Validating graph integrity and compiling into a runnable `CompiledStateGraph`.

5. **Invocation & Execution (`graph_builder.invoke`)**:
   - Running the compiled graph with an initial payload and observing state transitions.

---

## 📁 Folder Structure

```
Basic-workflow/
├── app.ipynb      # Interactive Jupyter Notebook with state graph examples
└── README.md      # Documentation
```

---

## 🚀 Getting Started

### 1. Prerequisites

- Python 3.9+
- Jupyter Notebook / JupyterLab or VS Code Jupyter extension

### 2. Install Required Dependencies

```bash
pip install langgraph typing-extensions ipykernel
```

### 3. Run the Notebook

Open `app.ipynb` in VS Code or run:

```bash
jupyter notebook app.ipynb
```

Execute cells sequentially to trace how the state moves through the graph nodes from `START` to `END`.
