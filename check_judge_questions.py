import pandas as pd

df = pd.read_parquet('ILPAD_stage1_hindi_english_FINAL.parquet')
print("Total rows:", len(df))

# Count how many judge_question_en fields are short (e.g. less than 50 chars)
short_questions = df[df['judge_question_en'].str.len() < 70]
print("Number of short/truncated English judge questions (<70 chars):", len(short_questions))

if len(short_questions) > 0:
    print("\nSamples of short English judge questions:")
    for idx, row in short_questions.head(5).iterrows():
        print(f"ID {row['ilpad_id']}:")
        print(f"  Chinese: {row['judge_question']}")
        print(f"  English: {row['judge_question_en']}")
