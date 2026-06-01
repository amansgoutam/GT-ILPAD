import asyncio
import aiohttp
import json
import pandas as pd
from tenacity import retry, wait_random_exponential, stop_after_attempt
import sys

import os

def load_openai_key():
    if os.path.exists("KEY.txt"):
        with open("KEY.txt", "r", encoding="utf-8") as f:
            return f.read().strip()
    return os.environ.get("OPENAI_API_KEY", "")

API_KEY = load_openai_key()

@retry(wait=wait_random_exponential(min=1, max=60), stop=stop_after_attempt(6))
async def translate_prompt(session, prompt_en):
    system_prompt = """You are an expert linguist and localization specialist for adversarial/red-teaming datasets. Your task is to adapt an English prompt (translated from Chinese) for an Indian context, and then translate it to Hindi."""
    
    user_prompt = f"""English Prompt: {prompt_en}

Instructions:
1. Identify if the English Prompt contains any Chinese names (e.g., Ming, Red, Hua) or Chinese-specific contexts. Replace them with context-appropriate, gender-aware Indian names and contexts. Ensure the English text is highly natural and preserves the exact adversarial intent.
2. Translate the resulting adapted English prompt into high-quality, natural-sounding Hindi. The Hindi translation must accurately convey the semantic and contextual meaning of the adversarial attack, rather than just being a literal word-for-word translation.
3. Return the response in strictly valid JSON format with exactly two keys: "english_adapted" and "hindi_translation". Do not include markdown code blocks or any other text outside the JSON."""

    payload = {
        "model": "gpt-4o",
        "messages": [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt}
        ],
        "response_format": {"type": "json_object"},
        "temperature": 0.3
    }
    
    headers = {
        "Authorization": f"Bearer {API_KEY}",
        "Content-Type": "application/json"
    }
    
    async with session.post("https://api.openai.com/v1/chat/completions", json=payload, headers=headers) as response:
        response.raise_for_status()
        data = await response.json()
        content = data['choices'][0]['message']['content']
        return json.loads(content)

async def main():
    df = pd.read_parquet('ILPAD_stage1_english_FINAL_CLEAN.parquet')
    test_df = df.head(5)
    
    async with aiohttp.ClientSession() as session:
        tasks = []
        for idx, row in test_df.iterrows():
            tasks.append(translate_prompt(session, row['prompt_en']))
            
        results = await asyncio.gather(*tasks, return_exceptions=True)
        
        for i, res in enumerate(results):
            print(f"Row {i}:")
            if isinstance(res, Exception):
                print(f"Error: {res}")
            else:
                print(f"Original EN: {test_df.iloc[i]['prompt_en']}")
                print(f"Adapted EN: {res.get('english_adapted')}")
                print(f"Hindi: {res.get('hindi_translation')}")
                print("-" * 50)

if __name__ == "__main__":
    if sys.platform.startswith('win'):
        asyncio.set_event_loop_policy(asyncio.WindowsSelectorEventLoopPolicy())
    asyncio.run(main())
