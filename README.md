# 🚀 LangGraph & LangChain Project Setup

This project uses **uv** for ultra-fast, reproducible Python dependency management.

## **📁 1. Project Initialization & Navigation**
Open your terminal and run the following to create your workspace:

```Bash
# Create the project folder
mkdir langgraph-automation-bot

# Move into the project folder
cd langgraph-automation-bot
```
## 📦 1. Prerequisites
Ensure you have **uv** installed:
*   **Windows (PowerShell):** `powershell -c "irm [https://astral.sh/uv/install.psl](https://astral.sh/uv/install.psl) | iex"`
*   **macOS/Linux:** `curl -LsSf [https://astral.sh/uv/install.sh](https://astral.sh/uv/install.sh) | sh`

* **Use Pip command:** `pip install uv`
---

## 🛠️ 2. Environment Initialization

1.  **Initialize the project:**
    ```bash
    uv init
    ```
2.  **Force-create the virtual environment and sync dependencies:**
    If the `.venv` folder does not appear automatically, run:
    ```bash
    uv sync
    ```
    or
    ```bash
    uv venv
    ```
    *This command reads the `pyproject.toml`, creates a local `.venv`, and generates the `uv.lock` file.*
3. **Activate the virtual Environment**
    ```bash
    .ven\Scripts\activate
    ```
---

## 🖥️ 3. VS Code Configuration

### Selecting the Interpreter
If VS Code does not automatically detect the environment:
1.  Open the **Command Palette**: `Ctrl+Shift+P` (or `Cmd+Shift+P`).
2.  Type **"Python: Select Interpreter"**.
3.  If `.venv` is not listed:
    *   Select **"+ Enter interpreter path..."**.
    *   Click **"Find..."**.
    *   Navigate to: 
        *   **Windows:** `.venv/Scripts/python.exe`
        *   **Mac/Linux:** `.venv/bin/python`
4.  **Pro Tip:** If it still doesn't show, run the command **"Developer: Reload Window"** from the Command Palette.

5. **Add dependencies using uv**
```bash
uv add "langchain~=1.0" "langgraph~=1.1" "langchain-openai" "langsmith" "fastapi" "uvicorn[standard]" "pydantic>=2.7,<3" "python-dotenv" "redis" "psycopg[binary]"
```
6. **Security Considerations**

    Recent vulnerabilities affected LangChain ecosystem packages. Always:
 - pin versions
 - audit dependencies
 - sanitize tool outputs
 - avoid unsafe deserialization
 - validate user inputs
---

## 🔑 4. Configuration & Secrets

1.  Create a `.env` file in the root directory.
2.  Add your API keys:
    ```env
    OPENAI_API_KEY=sk-your-key-here
    LANGSMITH_API_KEY=lsv2_pt_...
    LANGSMITH_TRACING=true
    ```
3.  Ensure `.env` is listed in your `.gitignore` to prevent leaking secrets.

---

## 🧪 5. Verification

To verify the setup and OpenAI connection, run:
```bash
uv run python test_setup.py
```

---

## 🏗️ 6. Project Structure (src layout)
```text
├── .env                # Private API keys
├── main.py             # Entry point
├── pyproject.toml      # Build metadata
├── src/
│   └── bot/
│       ├── state.py    # Graph State definitions
│       ├── graph.py    # Node and Edge logic
│       └── tools.py    # External tools/APIs
```

