# Personal Engineering & Academic Productivity Agent (Google ADK)

A personal AI productivity assistant built with the **Google Agent Development Kit (ADK)**, tailored for Mechanical Engineering coursework, embedded systems development, and technical portfolio tracking.

## Key Capabilities

* **`workbench` (Code Execution & Embedded Cross-Compilation):** Executes Python scripts and compiles native C++ (`g++ -std=c++17`) in isolated temporary directories, or cross-compiles embedded firmware via **PlatformIO** for `esp32`, `arduino_nano`, `uno_r3`, and `stm32g474` targets.
* **`drafting_table` (Engineering Problem Scaffolding):** Structures step-by-step problem breakdowns, boundary conditions, coordinate systems, and governing equations for **Statics**, **Engineering Mathematics**, and **Fluid Mechanics**.
* **`portfolio_archiver` (Project & Milestone Tracking):** Performs JSON CRUD operations (`add` / `update`) on a local `portfolio_archive.json` database to log engineering projects, hackathons, case studies, and competition awards.

## Project Structure
```
personal_agent_ADK/
└── personal_agent_kevin/
    ├── __init__.py
    ├── agent.py              # ADK root_agent definition, persona, and tool bindings
    ├── tools.py              # Custom tool implementations (workbench, drafting_table, portfolio_archiver)
    ├── portfolio_archive.json # Auto-generated local project/award archive
    └── .env                  # Environment configuration (ignored by Git)
```
## Google ADK Personal Agent Setup (Windows PowerShell)

A step-by-step guide to creating and running a personal AI agent using the Google Agent Development Kit (ADK) on Windows.

## Prerequisites
* **Python 3.14** installed (accessible via the `py` launcher)
* **Google Gemini API Key**


## Setup & Installation

1. **Create and navigate to a new project directory:**
   ```powershell
   cd ~
   mkdir adk_project
   cd adk_project
   ```

2. **Create a Python virtual environment:**
   ```powershell
   py -3.14 -m venv .venv
   ```

3. **Allow local PowerShell script execution (if not already enabled):**
   ```powershell
   Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
   ```

4. **Activate the virtual environment:**
   ```powershell
   .\.venv\Scripts\Activate.ps1
   ```

5. **Install Google ADK:**
   ```powershell
   pip install google-adk
   ```

6. **Initialize a new ADK agent project:**
   ```powershell
   adk create personal_agent
   ```

---

## Configuration

7. **Open the `.env` file to add your API key:**
   ```powershell
   cd personal_agent
   notepad .env
   ```

8. **Update `.env` with your credentials and model configuration:**
   ```env
   GOOGLE_GENAI_USE_ENTERPRISE=FALSE
   GOOGLE_API_KEY=your_api_key
   GEMINI_MODEL=gemini-flash-lite-latest
   ```
   *(Save and close Notepad after editing.)*

9. **Verify the `.env` file contents:**
   ```powershell
   Get-Content .env
   ```

---

## Running the Agent

10. **Return to the parent project directory:**
    ```powershell
    cd ..
    ```

11. **Run the agent in the terminal to test:**
    ```powershell
    adk run personal_agent
    ```
