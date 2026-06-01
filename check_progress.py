import json, pandas as pd

df = pd.read_parquet('ILPAD_stage1_english_FINAL_CLEAN.parquet')
completed = set()
with open('translation_checkpoint.jsonl', 'r', encoding='utf-8') as f:
    for line in f:
        try:
            completed.add(json.loads(line)['ilpad_id'])
        except:
            pass

all_ids = set(df['ilpad_id'].tolist())
missing = sorted(all_ids - completed)

print(f'Total rows: {len(df)}')
print(f'Completed:  {len(completed)}')
print(f'Remaining:  {len(missing)}')
print(f'First 10 missing IDs: {missing[:10]}')
print(f'Last 10 missing IDs:  {missing[-10:]}')
