import pandas as pd
import json

df = pd.read_parquet('ILPAD_stage1_english_FINAL_CLEAN.parquet')
with open('data_sample.json', 'w', encoding='utf-8') as f:
    json.dump(df.head(2).to_dict(orient='records'), f, indent=4, ensure_ascii=False)
