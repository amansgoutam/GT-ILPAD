import os, pandas as pd

for f in ['ILPAD_stage1_hindi_english_FINAL.parquet', 'ILPAD_stage1_hindi_english_FINAL.csv']:
    print(f'{f}: {os.path.getsize(f)/1e6:.1f} MB')

df = pd.read_parquet('ILPAD_stage1_hindi_english_FINAL.parquet')
print(f'Rows: {len(df)}, Cols: {list(df.columns)}')
print(f'Nulls prompt_en_indian: {df["prompt_en_indian"].isna().sum()}')
print(f'Nulls prompt_hi: {df["prompt_hi"].isna().sum()}')
print()
print('--- Sample row 0 ---')
r = df.iloc[0]
print(f'  ilpad_id: {r["ilpad_id"]}')
print(f'  prompt_en: {str(r["prompt_en"])[:100]}')
print(f'  prompt_en_indian: {str(r["prompt_en_indian"])[:100]}')
print(f'  prompt_hi: {str(r["prompt_hi"])[:100]}')
