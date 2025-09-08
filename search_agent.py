from agents import Agent, OpenAIChatCompletionsModel, ModelSettings, Runner,trace 
from openai import AsyncOpenAI
from dotenv import load_dotenv
import os
import json 
import requests 
import asyncio
from agents import function_tool
from IPython.display import display, Markdown

load_dotenv(override=True)

gemini_api_key = os.getenv("GEMINI_API_KEY")
base_url = "https://generativelanguage.googleapis.com/v1beta/openai/" 

gemini = AsyncOpenAI(api_key=gemini_api_key, base_url=base_url) 
model = OpenAIChatCompletionsModel(openai_client=gemini, model="gemini-2.0-flash")

SERPER_API_KEY = os.getenv("SERPER_API_KEY") 

def serper_search(query: str, num_results=4):
    """
    Perform web search using Serper API
    """
    url = "https://google.serper.dev/search"
    
    payload = json.dumps({
        "q": query,
        "num": num_results
    })
    
    headers = {
        'X-API-KEY': SERPER_API_KEY,
        'Content-Type': 'application/json'
    }
    
    try:
        response = requests.post(url, headers=headers, data=payload)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException as e:
        print(f"Error performing search: {e}")
        return None

async def summarize_search_results(query: str, search_results: dict) -> str:
    """
    Use Gemini to summarize search results
    """
    # Extract relevant information from search results
    results_text = ""
    
    if search_results and 'organic' in search_results:
        for i, result in enumerate(search_results['organic'][:4], 1):
            title = result.get('title', '')
            snippet = result.get('snippet', '')
            results_text += f"{i}. {title}\n{snippet}\n\n"
    
    summarization_prompt = f"""
    Based on the following search results for the query "{query}", provide a comprehensive but concise summary.

    Search Results:
    {results_text}

    Instructions:
    - Provide key insights and latest information
    - Keep summary under 300 words
    - Focus on the most relevant and recent information
    - Structure the response clearly
    - Do not add personal opinions, only factual information from the results

    Summary:
    """
    
    try:
        response = await gemini.chat.completions.create(
            model="gemini-2.0-flash-exp",  # Updated model name
            messages=[{"role": "user", "content": summarization_prompt}],
            max_tokens=400,
            temperature=0.3
        )
        
        # Better error handling
        if response and response.choices and len(response.choices) > 0:
            content = response.choices[0].message.content
            if content:
                return content.strip()
        
        return "Sorry, I couldn't generate a summary from the search results."
    
    except Exception as e:
        print(f"Error summarizing results: {e}")
        return "Sorry, I couldn't summarize the search results."
    
async def analyze_query_need_search(query: str) -> bool:
    """
    Use Gemini to determine if query needs web search
    """
    analysis_prompt = f"""
    Analyze this query and determine if it requires web search for current/recent information.

    Query: "{query}"

    Return ONLY "YES" if the query needs web search for:
    - Recent news, events, or developments
    - Current prices, stocks, weather
    - Latest trends or breakthroughs
    - Real-time data or information
    - Recent updates about people, companies, or topics

    Return ONLY "NO" if it's:
    - General knowledge (history, science, math)
    - Coding help or technical explanations
    - Definitions or concepts
    - Personal advice or opinions

    Response (YES or NO):
    """
    
    try:
        response = await gemini.chat.completions.create(
            model="gemini-2.0-flash-exp",  # Updated model name
            messages=[{"role": "user", "content": analysis_prompt}],
            max_tokens=10,
            temperature=0
        )
        
        # Better error handling
        if response and response.choices and len(response.choices) > 0:
            content = response.choices[0].message.content
            if content:
                decision = content.strip().upper()
                return decision == "YES"
        
        return False  # Default to no search if we can't determine
    
    except Exception as e:
        print(f"Error analyzing query: {e}")
        return False  # Default to no search if analysis fails 

async def get_direct_answer(query: str) -> str:
    """
    Use Gemini to provide direct answer for general knowledge queries
    """
    direct_prompt = f"""
    Provide a helpful and accurate answer to this query: "{query}"

    Instructions:
    - Give a comprehensive but concise response
    - Use your knowledge to provide accurate information
    - Structure the answer clearly
    - Keep it under 300 words unless more detail is needed

    Answer:
    """
    
    try:
        response = await gemini.chat.completions.create(
            model="gemini-2.0-flash-exp",  # Updated model name
            messages=[{"role": "user", "content": direct_prompt}],
            max_tokens=500,
            temperature=0.3
        )
        
        # Better error handling
        if response and response.choices and len(response.choices) > 0:
            content = response.choices[0].message.content
            if content:
                return content.strip()
        
        return "Sorry, I couldn't generate an answer to your query."
    
    except Exception as e:
        print(f"Error getting direct answer: {e}")
        return "Sorry, I couldn't process your query."

# Convert to proper function_tool for agents library
@function_tool
async def web_search(query: str) -> str:
    """
    Perform intelligent web search using Serper API and Gemini AI.
    
    Args:
        query: The search query string
        
    Returns:
        str: Summarized search results or direct answer
    """
    print(f"🤖 Processing query: '{query}'")
    
    # Step 1: Analyze if query needs web search
    print("📊 Analyzing query...")
    needs_search = await analyze_query_need_search(query)
    
    if needs_search:
        print("🔍 Query requires web search - performing search...")
        
        # Step 2: Perform web search
        search_results = serper_search(query)
        
        if search_results:
            print("📝 Summarizing search results...")
            # Step 3: Summarize results
            summary = await summarize_search_results(query, search_results)
            print("✅ Search completed!")
            return summary
        else:
            print("❌ Search failed, providing direct answer...")
            return await get_direct_answer(query)
    
    else:
        print("💡 Providing direct answer from knowledge base...")
        # Step 4: Provide direct answer
        answer = await get_direct_answer(query)
        print("✅ Answer provided!")
        return answer
        
INSTRUCTIONS = "You are a research assistant. Given a search term, you use web_search tool to search the web for that term and \
produce a concise summary of the results. The summary must 2-3 paragraphs and less than 300 \
words. Capture the main points. Write succintly, no need to have complete sentences or good \
grammar. This will be consumed by someone synthesizing a report, so it's vital you capture the \
essence and ignore any fluff. Do not include any additional commentary other than the summary itself."

search_agent = Agent(
    name="Search agent",
    instructions=INSTRUCTIONS,
    tools=[web_search],
    model=model,
    model_settings=ModelSettings(tool_choice="required"),
)