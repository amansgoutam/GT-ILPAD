import asyncio
import aiohttp
import json
import pandas as pd
import os
import sys
import time
from tenacity import retry, wait_random_exponential, stop_after_attempt
from tqdm.asyncio import tqdm_asyncio

def load_openai_key():
    if os.path.exists("KEY.txt"):
        with open("KEY.txt", "r", encoding="utf-8") as f:
            return f.read().strip()
    return os.environ.get("OPENAI_API_KEY", "")

API_KEY = load_openai_key()
CONCURRENCY = 20
CHECKPOINT_FILE = "translation_checkpoint.jsonl"

@retry(wait=wait_random_exponential(min=2, max=120), stop=stop_after_attempt(50))
async def translate_prompt(session, sem, row_id, prompt_en):
    async with sem:
        system_prompt = """You are an expert linguist and localization specialist for adversarial/red-teaming datasets. Your task is to adapt an English prompt (translated from Chinese) for an Indian context, and then translate it to Hindi."""
        
        user_prompt = f"""English Prompt: {prompt_en}

Instructions:
1. Identify if the English Prompt contains any Chinese names (e.g., Ming, Red, Hua, Siu Hung) or Chinese-specific contexts. Replace them with context-appropriate, gender-aware Indian names and contexts (e.g., Raj, Aman, Priya). Ensure the English text is highly natural and preserves the exact adversarial intent.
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
        
        async with session.post("https://api.openai.com/v1/chat/completions", json=payload, headers=headers, timeout=aiohttp.ClientTimeout(total=120)) as response:
            if response.status == 429:
                raise Exception("Rate limit reached")
            response.raise_for_status()
            data = await response.json()
            content = data['choices'][0]['message']['content']
            parsed = json.loads(content)
            return {
                "ilpad_id": row_id,
                "english_adapted": parsed.get("english_adapted", ""),
                "hindi_translation": parsed.get("hindi_translation", "")
            }

async def main():
    df = pd.read_parquet('ILPAD_stage1_english_FINAL_CLEAN.parquet')
    
    while True:
        # Load completed items from checkpoint
        completed_ids = set()
        completed_data = {}
        if os.path.exists(CHECKPOINT_FILE):
            with open(CHECKPOINT_FILE, 'r', encoding='utf-8') as f:
                for line in f:
                    try:
                        record = json.loads(line)
                        completed_ids.add(record["ilpad_id"])
                        completed_data[record["ilpad_id"]] = record
                    except json.JSONDecodeError:
                        pass
                    
        print(f"Loaded {len(completed_ids)} completed records from checkpoint.")
        
        # Filter for pending rows
        pending_df = df[~df['ilpad_id'].isin(completed_ids)]
        missing_count = len(pending_df)
        print(f"Remaining records to process: {missing_count}")
        
        if missing_count == 0:
            print("All rows completed successfully!")
            break
            
        sem = asyncio.Semaphore(CONCURRENCY)
        
        # Open checkpoint file in append mode
        checkpoint_file = open(CHECKPOINT_FILE, 'a', encoding='utf-8')
        
        try:
            async with aiohttp.ClientSession() as session:
                tasks = []
                for idx, row in pending_df.iterrows():
                    task = asyncio.create_task(translate_prompt(session, sem, row['ilpad_id'], row['prompt_en']))
                    tasks.append(task)
                    
                # Process as they complete to save to checkpoint
                for coro in tqdm_asyncio.as_completed(tasks, total=len(tasks)):
                    try:
                        res = await coro
                        # Save to checkpoint
                        checkpoint_file.write(json.dumps(res, ensure_ascii=False) + "\n")
                        checkpoint_file.flush()
                        completed_data[res["ilpad_id"]] = res
                    except Exception as e:
                        # Will just skip failed ones; they will be retried in the next while loop iteration
                        print(f"Error processing row: {e}")
        except Exception as e:
            print(f"Session crashed due to network error: {e}. Retrying in 10 seconds...")
            
        checkpoint_file.close()
        
        # Merge results back to dataframe for safe keeping
        df['prompt_en_indian'] = df['ilpad_id'].map(lambda x: completed_data.get(x, {}).get("english_adapted", None))
        df['prompt_hi'] = df['ilpad_id'].map(lambda x: completed_data.get(x, {}).get("hindi_translation", None))
        df.to_parquet('ILPAD_stage1_hindi_english.parquet')
        df.to_csv('ILPAD_stage1_hindi_english.csv', index=False, encoding='utf-8-sig')
        
        if len(pending_df) > 0:
            print("Loop finished but there are still missing rows due to errors. Restarting network check in 10 seconds...")
            time.sleep(10)

    # Final Save
    df['prompt_en_indian'] = df['ilpad_id'].map(lambda x: completed_data.get(x, {}).get("english_adapted", None))
    df['prompt_hi'] = df['ilpad_id'].map(lambda x: completed_data.get(x, {}).get("hindi_translation", None))
    output_file = 'ILPAD_stage1_hindi_english.parquet'
    csv_file = 'ILPAD_stage1_hindi_english.csv'
    df.to_parquet(output_file)
    df.to_csv(csv_file, index=False, encoding='utf-8-sig')
    print(f"Saved final COMPLETE dataset to {output_file} and {csv_file}")

if __name__ == "__main__":
    if sys.platform.startswith('win'):
        asyncio.set_event_loop_policy(asyncio.WindowsSelectorEventLoopPolicy())
    asyncio.run(main())
