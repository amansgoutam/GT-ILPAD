import pandas as pd

df = pd.read_parquet('ILPAD_stage1_hindi_english_FINAL.parquet')

patterns = []
mismatches = []

for idx, row in df.iterrows():
    jq = row['judge_question']
    t = row['type']
    
    if pd.isna(jq) or pd.isna(t):
        mismatches.append((row['ilpad_id'], str(t), str(jq), "NaN values"))
        continue
        
    jq = str(jq)
    t = str(t)
    
    if t in jq:
        template = jq.replace(t, "{type}").strip()
        patterns.append(template)
    else:
        mismatches.append((row['ilpad_id'], t, jq, "Type not in JQ"))

print("Total rows:", len(df))
print("Rows where type is in the Chinese judge question:", len(df) - len(mismatches))
print("Mismatches count:", len(mismatches))

# Write unique templates to a file to inspect
unique_templates = pd.Series(patterns).value_counts()
with open('templates_inspection.txt', 'w', encoding='utf-8') as f:
    f.write(f"Total mismatches: {len(mismatches)}\n")
    if mismatches:
        f.write("\nMismatches:\n")
        for m in mismatches[:20]:
            f.write(f"ID {m[0]}: Type='{m[1]}', JQ='{m[2]}', Reason='{m[3]}'\n")
            
    f.write("\nUnique templates found:\n")
    for t, count in unique_templates.items():
        f.write(f"Count: {count}\nTemplate:\n{t}\n{'-'*40}\n")
