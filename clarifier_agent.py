from openai import AsyncOpenAI
from dotenv import load_dotenv
import os

load_dotenv(override=True)

groq_api_key = os.getenv("GROQ_API_KEY")
groq = AsyncOpenAI(api_key=groq_api_key, base_url="https://api.groq.com/openai/v1")

class ClarifierAgent:
    async def ask_questions(self, query: str) -> list[str]:
        prompt = f"Based on this query: '{query}', ask 2-3 specific questions to clarify the user's intent, context, or details needed for deep research. If the query is clear, return an empty list."
        response = await groq.chat.completions.create(
            model="openai/gpt-oss-120b",
            messages=[{"role": "user", "content": prompt}],
            max_tokens=200
        )
        content = response.choices[0].message.content.strip()
        if not content or "no questions" in content.lower():
            return []
        questions = [q.strip("- ").strip() for q in content.split("\n") if q.strip()]
        return questions[:3]  # Limit to 3
