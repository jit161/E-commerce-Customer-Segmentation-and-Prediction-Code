# Project Setup & Execution Guide (VS Code)

Follow the steps below to download the project, set up a virtual environment, configure the Python interpreter in VS Code, install dependencies, and run the Streamlit application.

## Prerequisites
- [Python](https://www.python.org/downloads/) installed on your system
- [Visual Studio Code (VS Code)](https://code.visualstudio.com/)

---

## Getting Started

### 1. Download the Project
You can either clone this repository using Git or download it as a ZIP file:
- **Using Git:** Open your terminal and run:
  ```bash
  git clone [https://github.com/jit161/E-commerce-Customer-Segmentation-and-Prediction-Code.git](https://github.com/jit161/E-commerce-Customer-Segmentation-and-Prediction-Code.git)
  ```
- **As a ZIP:** Click the green **Code** button on the repository page and select **Download ZIP**. Extract the files to a folder on your computer.

### 2. Open the Project in VS Code
Open VS Code and select **File > Open Folder...**, then choose the folder containing the project files.

---

## Step-by-Step Setup

### 3. Create a Virtual Environment
Open the integrated terminal in VS Code and run:
```bash
python -m venv .venv
```

### 4. Activate the Virtual Environment (Windows PowerShell)
Run the following commands to allow script execution for the current session and activate the environment:
```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\.venv\Scripts\Activate.ps1
```

### 5. Upgrade Pip and Install Dependencies
```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### 6. Set the VS Code Python Interpreter
1. Press `Ctrl + Shift + P` (or `Cmd + Shift + P` on macOS).
2. Type and select **Python: Select Interpreter**.
3. Choose `./.venv/Scripts/python.exe` (Windows) or `./.venv/bin/python` (macOS/Linux).

---

## Running the Application
Once the setup is complete, start the Streamlit app by running:
```bash
py -m streamlit run app.py
