# LMS Quiz Automation Agent

Automates quiz solving on your university LMS using AI and browser automation.

## Quick Setup

### 1. Create Virtual Environment
```bash
python -m venv venv
venv\Scripts\activate
```

### 2. Install Dependencies
```bash
pip install -r requirements.txt
```

### 3. Configure Your Settings

Edit `quiz_agent.py` and update these constants:

```python
USERNAME = "your-student-id"           # Your LMS username
PASSWORD = "Eee123456%"             # Your LMS password
QUIZ_URL = "https://lms.uofk.edu/mod/resource/view.php?id=13211"             # Full URL to the quiz
QUIZ_SOLUTION_PDF = "QUIZ NUMBER 1.pdf" # Path to your quiz solutions PDF
```

### 4. Set Google API Key
```bash
set GOOGLE_API_KEY=your-google-api-key-here
```

Get your API key from: https://aistudio.google.com/apikey

### 5. Run the Agent
```bash
python quiz_agent.py
```

## What It Does

1. Extracts quiz solutions from your PDF
2. Logs into your LMS
3. Navigates to the quiz
4. Answers questions using the solutions
5. Submits the quiz

## Notes

- The browser window will open so you can watch the automation
- Make sure your quiz solutions PDF is accessible
- The agent uses Gemini 2.5 Flash for better accuracy
