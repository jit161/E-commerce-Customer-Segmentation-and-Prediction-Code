# Project Setup & Execution Guide (VS Code)

Follow the steps below to set up a virtual environment, configure the Python interpreter in VS Code, install dependencies, and run the Streamlit application.

## Prerequisites
- [Python](https://www.python.org/downloads/) installed on your system
- [Visual Studio Code (VS Code)](https://code.visualstudio.com/)

---

## Step-by-Step Setup

### 1. Create a Virtual Environment
Open the integrated terminal in VS Code and run:
```bash
python -m venv .venv
```

### 2. Activate the Virtual Environment (Windows PowerShell)
Run the following commands to allow script execution for the current session and activate the environment:
```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\.venv\Scripts\Activate.ps1
```

### 3. Upgrade Pip and Install Dependencies
```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### 4. Set the VS Code Python Interpreter
1. Press `Ctrl + Shift + P` (or `Cmd + Shift + P` on macOS).
2. Type and select **Python: Select Interpreter**.
3. Choose `./.venv/Scripts/python.exe` (Windows) or `./.venv/bin/python` (macOS/Linux).

---

## Running the Application
Once the setup is complete, start the Streamlit app by running:
```bash
py -m streamlit run app.py

