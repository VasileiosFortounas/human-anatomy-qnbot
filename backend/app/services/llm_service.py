# backend/app/services/llm_service.py
from backend.app.core.config import settings
from groq import Groq # *** CHANGED: Import Groq client ***
import asyncio

# Initialize the Groq client using the securely loaded API key
# Groq handles async operations well.
client = Groq(api_key=settings.groq_api_key) # *** CHANGED: Use groq_api_key ***

async def get_qnbot_response(query: str) -> str:
    """
    Makes a real asynchronous API call to the Groq LLM.
    """
    system_prompt = (
        "You are the Human Anatomy QNBOT. Your purpose is to provide short, factual, "
        "and accurate answers about the human body, specifically focusing on bones, "
        "organs, and physiology. If the question is non-anatomy related, politely refuse."
    )
    
    try:
        # 2. Make the asynchronous call to the Groq API
        # Using a fast Llama model supported by Groq
        completion = await asyncio.to_thread( # Groq client is synchronous, so we run it in a thread
            client.chat.completions.create,
            model="llama-3.1-8b-instant", # A fast, high-quality model available on Groq
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": query}
            ],
            temperature=0.2, 
            max_tokens=200 
        )
        
        return completion.choices[0].message.content.strip()

    except Exception as e:
        print(f"\n--- Groq API Error ---\n{e}\n--------------------\n")
        return (
            "ERROR: The QNBOT failed to retrieve an answer from Groq. "
            "Please check your API key and network connection."
        )