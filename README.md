# 🧠 Python Writing AI Agent 

**Python Writing AI Agent** is an AI-powered agent built with [CrewAI](https://docs.crewai.com/) that autonomously plans, writes, and tests Python code based on a user-defined assignment.

---

## 🚀 Features

- 🤖 **Autonomous Coding**: Plans the approach, writes Python code, executes it, and reviews the output.
- 🧼 **Clean Code**: Follows Python best practices for maintainable and readable code.
- 📄 **Result Export**: Outputs both code and execution result to a file.

---

## 🛠️ How It Works

1. You define a Python coding assignment (via `assignment` variable).
2. The `coder` agent:
   - Plans the solution
   - Writes the code
   - Executes and reviews it
3. The result is saved in `code_output.txt`.

---

- [Python 3.11+](https://www.python.org/downloads/)
- [`uv`](https://github.com/astral-sh/uv) (fast dependency manager)  
- [Docker Desktop](https://www.docker.com/products/docker-desktop/) (required for CrewAI safe code execution)

---

## 📦 Installation

```bash
uv sync
```

## 🧪 Example Usage

```bash
crewai run
```