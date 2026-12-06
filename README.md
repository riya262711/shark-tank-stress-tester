# 🦈 Shark Tank Pitch Stress-Tester

A multi-agent AI application that stress-tests your startup pitch using a panel of AI Sharks. Built with **CrewAI**, **Google Gemini**, and **Streamlit**, each Shark independently evaluates your business model, numbers, and market viability to give you sharp, investor-style feedback before you pitch for real.

## ✨ Features

- **Multi-Agent Shark Panel:** Separate AI agents (defined in `sharks.py`) analyze your pitch from different investor perspectives.
- **Fast & Lightweight:** Powered by Google's `gemini-3.5-flash-lite` model via `google-genai`.
- **Interactive Web UI:** Clean Streamlit interface to enter your pitch details and review feedback in real time.

## 🛠️ Tech Stack

- **Language:** Python 3.12
- **Agent Framework:** CrewAI (`crewai[google-genai]`)
- **LLM:** Google Gemini (`gemini-3.5-flash-lite`)
- **Frontend:** Streamlit

## 📂 Project Structure

```text
Shark-tank-pitch-tester/
├── app.py              # Streamlit UI and app entry point
├── sharks.py           # CrewAI Shark agents, tasks, and crew setup
├── requirements.txt    # Python dependencies
├── .gitignore          # Excludes .env, .venv, and cache files
└── README.md           # Project documentation
```

## 🚀 Run Locally

### 1. Clone the repository
```bash
git clone [https://github.com/devd07/Shark-tank-pitch-tester.git](https://github.com/devd07/Shark-tank-pitch-tester.git)
cd Shark-tank-pitch-tester
```

### 2. Create and activate a Python 3.12 virtual environment
**Windows (PowerShell):**
```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
```

**macOS / Linux:**
```bash
python3.12 -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Set up your API key
Create a `.env` file in the root folder and add your Google Gemini API key:
```env
GEMINI_API_KEY="your_gemini_api_key_here"
```

### 5. Launch the app
```bash
streamlit run app.py
```
