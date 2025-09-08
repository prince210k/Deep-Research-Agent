from pydantic import BaseModel, Field
from agents import Agent, OpenAIChatCompletionsModel, function_tool,ModelSettings
from openai import AsyncOpenAI
from dotenv import load_dotenv
import sendgrid
from typing import Dict
from sendgrid import SendGridAPIClient
from sendgrid.helpers.mail import Mail, Email, To, Content
import os

load_dotenv(override=True)

gemini_api_key = os.getenv("GEMINI_API_KEY")
base_url = "https://generativelanguage.googleapis.com/v1beta/openai/" 

gemini = AsyncOpenAI(api_key=gemini_api_key, base_url=base_url) 
model = OpenAIChatCompletionsModel(openai_client=gemini, model="gemini-2.0-flash")

@function_tool
def send_html_email(subject: str, html_body: str) -> Dict[str, str]:
    """ Send out an email with the given subject and HTML body to all sales prospects """
    print(f"DEBUG: Sending email with subject: {subject}")
    print(f"DEBUG: Email body length: {len(html_body)} characters")
    
    try:
        sg = sendgrid.SendGridAPIClient(api_key=os.environ.get('SENDGRID_API_KEY'))
        from_email = Email("princeg2108@gmail.com")  # Change to your verified sender
        to_email = To("princeg2108@gmail.com")  # Change to your recipient
        content = Content("text/html", html_body)
        mail = Mail(from_email, to_email, subject, content).get()
        response = sg.client.mail.send.post(request_body=mail)
        print(f"DEBUG: SendGrid response status: {response.status_code}")
        return {"status": "success", "sendgrid_status": response.status_code}
    except Exception as e:
        print(f"DEBUG: Error sending email: {str(e)}")
        return {"status": "error", "error": str(e)} 
    
INSTRUCTIONS = """You are able to send a nicely formatted HTML email based on a detailed report.
You will be provided with a detailed report. You should use your tool to send one email, providing the 
report converted into clean, well presented HTML with an appropriate subject line."""

email_agent = Agent(
    name="Email agent",
    instructions=INSTRUCTIONS,
    tools=[send_html_email],
    model_settings=ModelSettings(tool_choice="required"),
    model=OpenAIChatCompletionsModel(openai_client=gemini, model='gemini-2.0-flash')
)
