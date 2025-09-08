from pydantic import BaseModel, Field
from agents import Agent, OpenAIChatCompletionsModel
from openai import AsyncOpenAI
from dotenv import load_dotenv
import os

load_dotenv(override=True)

gemini_api_key = os.getenv("GEMINI_API_KEY")
base_url = "https://generativelanguage.googleapis.com/v1beta/openai/" 

gemini = AsyncOpenAI(api_key=gemini_api_key, base_url=base_url) 
model = OpenAIChatCompletionsModel(openai_client=gemini, model="gemini-2.0-flash")

NUMBER_OF_SEARCHES = 3 

INSTRUCTIONS = f"You are a helpfull research assistant. Given a query, Your task is to come up with relevant topics to web search for getting best answer to query. \
Output {NUMBER_OF_SEARCHES} terms to query for." 


class WebSearchItem(BaseModel):
    reason: str = Field(..., description="Your reasoning for why this search is important for query")
    
    query: str = Field(..., description="The term to search for on web")
    
class WebSearchPlan(BaseModel):
    searches: list[WebSearchItem] = Field(..., description=f"A list of web searches to perform to best answer the query")



planner_agent = Agent(
    name="PlannerAgent",
    instructions=INSTRUCTIONS,
    output_type=WebSearchPlan,
    model=model
)