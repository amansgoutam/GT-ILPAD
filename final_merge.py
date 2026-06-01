import json
import pandas as pd
import os

CHECKPOINT_FILE = "translation_checkpoint.jsonl"

print("Loading source parquet...")
df = pd.read_parquet('ILPAD_stage1_english_FINAL_CLEAN.parquet')
print(f"Source rows: {len(df)}")

print("Loading checkpoint...")
completed_data = {}
with open(CHECKPOINT_FILE, 'r', encoding='utf-8') as f:
    for line in f:
        try:
            record = json.loads(line)
            # Keep the last entry in case of duplicates (latest wins)
            completed_data[record["ilpad_id"]] = record
        except json.JSONDecodeError:
            pass

print(f"Checkpoint records loaded: {len(completed_data)}")

# Merge translations into dataframe
df['prompt_en_indian'] = df['ilpad_id'].map(lambda x: completed_data.get(x, {}).get("english_adapted", None))
df['prompt_hi']        = df['ilpad_id'].map(lambda x: completed_data.get(x, {}).get("hindi_translation", None))

# Verify completeness
null_en = df['prompt_en_indian'].isna().sum()
null_hi = df['prompt_hi'].isna().sum()
print(f"Rows with missing prompt_en_indian: {null_en}")
print(f"Rows with missing prompt_hi:        {null_hi}")

# Save final outputs
out_parquet = 'ILPAD_stage1_hindi_english_FINAL.parquet'
out_csv     = 'ILPAD_stage1_hindi_english_FINAL.csv'

df.to_parquet(out_parquet, index=False)
df.to_csv(out_csv, index=False, encoding='utf-8-sig')

print(f"\n✅ Saved FINAL parquet → {out_parquet}  ({os.path.getsize(out_parquet)/1e6:.1f} MB)")
print(f"✅ Saved FINAL CSV    → {out_csv}  ({os.path.getsize(out_csv)/1e6:.1f} MB)")
print(f"\nColumn list: {list(df.columns)}")
print(f"\nSample row 1:")
print(df.iloc[0][['ilpad_id','prompt_en','prompt_en_indian','prompt_hi']].to_dict())
