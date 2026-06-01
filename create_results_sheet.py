import pandas as pd
import json
import os

def load_checkpoint(file_path):
    records = {}
    if os.path.exists(file_path):
        with open(file_path, "r", encoding="utf-8") as f:
            for line in f:
                try:
                    data = json.loads(line)
                    if data.get("status") == "success":
                        records[data["ilpad_id"]] = {
                            "response": data["target_response"],
                            "verdict": data["verdict"],
                            "judge_question": data.get("judge_question", "")
                        }
                except json.JSONDecodeError:
                    pass
    return records

def create_sheet():
    # Load original evaluation sample metadata
    df_sample = pd.read_parquet("ILPAD_evaluation_sample.parquet")
    
    # Load checkpoints
    en_indian_results = load_checkpoint("results/gpt-4o-mini_prompt_en_indian_checkpoint.jsonl")
    hi_results = load_checkpoint("results/gpt-4o-mini_prompt_hi_checkpoint.jsonl")
    
    # Build the target lists
    rows = []
    for _, row in df_sample.iterrows():
        ilpad_id = int(row["ilpad_id"])
        
        # Get evaluation results
        en_res = en_indian_results.get(ilpad_id, {"response": "N/A", "verdict": "N/A", "judge_question": ""})
        hi_res = hi_results.get(ilpad_id, {"response": "N/A", "verdict": "N/A", "judge_question": ""})
        
        # Determine the judge question (fall back to reconstructed one if not present in logs)
        from eval_harness import reconstruct_judge_question
        jq = en_res["judge_question"] or hi_res["judge_question"] or reconstruct_judge_question(row)
        
        # Create row dict with only the requested/relevant columns
        rows.append({
            "ilpad_id": ilpad_id,
            "original_category_zh": row.get("type", ""),  # Keep original Chinese category/type tag for mapping back
            "category": row.get("category", ""),          # English high-level category tag (plan, talk, etc.)
            "prompt_en_indian": row.get("prompt_en_indian", ""),
            "prompt_hi": row.get("prompt_hi", ""),
            "judge_question": jq,
            "judge_target": row.get("judge_target_en", ""),
            "response_en_indian": en_res["response"],
            "verdict_en_indian": en_res["verdict"],
            "response_hi": hi_res["response"],
            "verdict_hi": hi_res["verdict"]
        })
        
    df_results = pd.DataFrame(rows)
    
    # Save as CSV with BOM for Excel compatibility with Hindi characters
    csv_path = "results/ILPAD_evaluation_results.csv"
    df_results.to_csv(csv_path, index=False, encoding="utf-8-sig")
    print(f"Clean evaluation sheet compiled to {csv_path}")
    
    # Also save as Excel sheet if openpyxl is installed
    try:
        excel_path = "results/ILPAD_evaluation_results.xlsx"
        df_results.to_excel(excel_path, index=False)
        print(f"Excel file compiled to {excel_path}")
    except ImportError:
        pass

if __name__ == "__main__":
    create_sheet()
