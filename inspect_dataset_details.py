import pandas as pd
import sys

# Write output to a text file with utf-8 encoding to avoid Windows console errors
with open('inspection_output.txt', 'w', encoding='utf-8') as f:
    f.write("--- English Dataset Clean ---\n")
    df_en = pd.read_parquet('ILPAD_stage1_english_FINAL_CLEAN.parquet')
    f.write(f"Shape: {df_en.shape}\n")
    f.write(f"Columns: {df_en.columns.tolist()}\n")
    f.write("\nUnique Types:\n")
    f.write(df_en['type'].value_counts().to_string())
    f.write("\n\nUnique Attacks:\n")
    f.write(df_en['attack'].value_counts().to_string())
    f.write("\n\nUnique Categories:\n")
    f.write(df_en['category'].value_counts().to_string())

    f.write("\n\n--- Hindi-English Dataset ---\n")
    df_hi = pd.read_parquet('ILPAD_stage1_hindi_english_FINAL.parquet')
    f.write(f"Shape: {df_hi.shape}\n")
    f.write(f"Columns: {df_hi.columns.tolist()}\n")
    if 'prompt_hi' in df_hi.columns:
        f.write(f"\nSample Hindi Prompt:\n{df_hi['prompt_hi'].iloc[0]}\n")
    else:
        # Let's print unique values of columns or the first row to see columns and contents
        f.write("\nFirst row of Hindi dataset:\n")
        f.write(str(df_hi.iloc[0].to_dict()))
        f.write("\n")
