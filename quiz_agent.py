import asyncio
import os
from pathlib import Path
from browser_use import Agent, Browser, ChatGoogle
from pdf_helper import extract_pdf_text, format_quiz_solutions

# LMS Credentials
LMS_URL = "https://lms.uofk.edu/login/index.php"
USERNAME = "stu184051"
PASSWORD = "Eee123456%"
QUIZ_URL = "https://lms.uofk.edu/mod/quiz/view.php?id=13210"

QUIZ_SOLUTION_PDF = "QUIZ NUMBER 1.pdf"


async def solve_quiz():
    """
    Browser agent that logs into LMS and attempts the quiz using provided solutions
    """
    
    # Extract PDF content
    pdf_path = Path(QUIZ_SOLUTION_PDF).resolve()
    quiz_solutions = ""
    
    if pdf_path.exists():
        print(f"📄 Extracting quiz solutions from: {pdf_path.name}")
        pdf_text = extract_pdf_text(str(pdf_path))
        quiz_solutions = format_quiz_solutions(pdf_text)
        print(f"✅ Extracted {len(pdf_text)} characters from PDF\n")
    else:
        print(f"⚠️  Warning: Quiz solutions PDF not found at {pdf_path}")
        print("The agent will attempt the quiz without reference material.\n")
    
    # Configure sensitive data for secure credential handling
    sensitive_data = {
        'lms_username': USERNAME,
        'lms_password': PASSWORD
    }
    
    # Initialize browser
    browser = Browser(
        headless=False,  # Set to True for background execution
    )
    
    # Create the agent with detailed task instructions
    task = f"""
    {quiz_solutions}
    
    Complete the following steps to solve the quiz:
    
    1. Navigate to {LMS_URL}
    
    2. LOGIN PROCESS (FOLLOW CAREFULLY):
       - Find the USERNAME field (usually labeled "Username" or has placeholder text)
       - Click on the username field ONLY
       - Type ONLY the username 'lms_username' from sensitive data
       - DO NOT type the password yet
       - Find the PASSWORD field (usually labeled "Password" or has type="password")
       - Click on the password field
       - Type ONLY the password 'lms_password' from sensitive data
       - Click the "Log in" or "Login" button
       - NEVER put both username and password in the same field
       - NEVER press Enter until both fields are filled correctly
    
    3. Wait for successful login and dashboard to load (wait at least 3 seconds)
    
    4. Navigate to the quiz at {QUIZ_URL}
    
    5. Click "Attempt quiz now" or "Continue the last attempt" or "Re-attempt quiz" button
    
    6. For each multiple choice question:
       - Read the question carefully
       - Match the question with the solutions provided above
       - Select the correct answer based on the quiz solutions
       - Click "Next" or "Next page" to proceed to the next question
       - Wait for the next question to load before proceeding
    
    7. After answering all questions, click "Finish attempt"
    
    8. Review your answers if prompted
    
    9. Click "Submit all and finish" to complete the quiz
    
    10. Confirm submission when asked by clicking "Submit all and finish" again if needed
    
    CRITICAL RULES:
    - NEVER put username and password in the same field
    - ALWAYS fill username field first, then password field separately
    - Use the quiz solutions provided at the top of this task
    - Match questions carefully by question number or text
    - Take your time to find the correct answer for each question
    - Wait for pages to load completely before taking action
    - If a question is not in the solutions, use your best judgment
    """
    
    agent = Agent(
        task=task,
        llm=ChatGoogle(model='gemini-2.5-flash'),  
        browser=browser,
        sensitive_data=sensitive_data,
        use_vision=True, 
        max_actions_per_step=10,
    )
    
    try:
        print("🤖 Starting quiz automation agent...")
        print(f"📚 Target: {QUIZ_URL}")
        print("⏳ This may take a few minutes...\n")
        
        result = await agent.run()
        
        print("\n✅ Agent completed!")
        print(f"Result: {result}")
        
    except Exception as e:
        print(f"\n❌ Error occurred: {str(e)}")
        raise
    finally:
        # Keep browser open for 10 seconds to see results
        await asyncio.sleep(10)


if __name__ == "__main__":
    # Check for Google API key
    if not os.getenv("GOOGLE_API_KEY"):
        print("⚠️  Warning: GOOGLE_API_KEY environment variable not set")
        print("Please set it with: set GOOGLE_API_KEY=your-key-here")
        exit(1)
    
    # Run the agent
    asyncio.run(solve_quiz())
