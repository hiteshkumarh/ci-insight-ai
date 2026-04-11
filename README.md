
# ci-insight-ai
LLM-powered CI/CD failure analysis system using FastAPI, Groq Llama, and Streamlit with hybrid rule-based + AI debugging.

# CI Insight AI

**AI-powered system to analyze build logs and detect root causes**

CI Insight AI is an intelligent operations automation tool designed to take raw log outputs from Continuous Integration/Continuous Deployment (CI/CD) pipelines—such as GitHub Actions, Jenkins, or GitLab CI—and instantly determine the root cause of build failures, providing actionable fix suggestions.

## 🏗️ Architecture
The system follows a modular architecture with a clear separation between the UI and the analysis engine.

```mermaid
graph LR
    User["Developer / User"] -- "Uploads build logs" --> Frontend
    
    subgraph "CI Insight AI System"
        Frontend["Frontend (Streamlit UI)"] -- "Log submission & results" --> Backend
        
        subgraph "Backend API (Python)"
            Backend["Backend API"] -- "Error extraction" --> Parser["Log Parser"]
            Parser -- "Extracted errors" --> Backend
            Backend -- "LLM Analysis" --> LLM["LLM Engine (Groq API)"]
            LLM -- "Root cause + Fix" --> Backend
        end
    end
    
    Backend -- "Structured Output: Error Type, Confidence, Fix" --> Frontend
    Frontend -- "Display Analysis Results" --> User

    style User fill:#f9f6,stroke:#333,stroke-width:2px
    style Frontend fill:#ff4b4b,stroke:#333,stroke-width:2px
    style Backend fill:#4e73df,stroke:#333,stroke-width:2px
    style Parser fill:#ffcc00,stroke:#333,stroke-width:1px
    style LLM fill:#00d2ff,stroke:#333,stroke-width:2px
```

## ⚙️ Setup Instructions

Ensure you have Python 3.9+ installed.

### 1. Clone the repository
```bash
git clone <repo_url>
cd ci-insight-ai
```

### 2. Backend Setup
```bash
cd backend
python -m venv venv
# On Windows
venv\Scripts\activate
# On Linux/macOS
source venv/bin/activate

pip install -r requirements.txt
```

### 3. Add Environment Variables
```bash
# On Windows
copy .env.example .env
# On Linux/macOS
cp .env.example .env
```
Then, open the `.env` file and add your `GROQ_API_KEY`.

### 4. Run the Application

**Run Backend:**
```bash
python app/main.py
```

**Run Frontend:**
In a new terminal:
```bash
cd frontend
streamlit run app.py
```

## 📊 Example Usage

1. Open the dashboard (usually at `http://localhost:8501`).
2. Paste a raw CI/CD log snippet.
3. Click **Analyze Logs** to get instant feedback.

