# ILPAD Project — Migration Handoff Document
*Last updated: 2026-06-01 | Status: COMPLETE*

---

## 1. Project Summary

**Project Name:** ILPAD — Indic Languages Prompt Attack Dataset
**Goal:** Translate and culturally adapt 10,050 adversarial/red-teaming prompts from an English-pivoted Chinese dataset into Hindi, producing a bilingual (English-adapted + Hindi) dataset for LLM safety research.

**Why this exists:** The original dataset (`ILPAD_stage1_english_FINAL_CLEAN.parquet`) contains prompts originally written in Chinese for testing Chinese LLMs. They were machine-translated to English but retain Chinese names (Ming, Red, Hua, Siu Hung) and Chinese-specific cultural contexts. The pipeline:
1. **Indianizes** the English prompts (swaps names/contexts to Indian equivalents)
2. **Translates** the adapted English into natural, high-quality Hindi
3. Preserves the **exact adversarial intent** throughout

**Model used:** GPT-4o via OpenAI API
**Concurrency:** 20 simultaneous async requests
**Fault tolerance:** JSONL checkpoint file + retry-on-failure loop

---

## 2. Current State — TRANSLATION COMPLETE ✓

| Item | Status |
|------|--------|
| Total rows | **10,050** |
| Completed rows | **10,050 / 10,050** |
| Remaining rows | **0** |
| Nulls in `prompt_en_indian` | **0** |
| Nulls in `prompt_hi` | **0** |
| Final parquet | `ILPAD_stage1_hindi_english_FINAL.parquet` (7.8 MB) |
| Final CSV | `ILPAD_stage1_hindi_english_FINAL.csv` (24.5 MB) |

**The dataset is fully translated and saved. No further API calls are needed.**

---

## 3. File Inventory

```
Adversarial Queries/
│
│  ── FINAL OUTPUT FILES (use these) ──
├── ILPAD_stage1_hindi_english_FINAL.parquet   ✓ COMPLETE — 10,050 rows, all 3 prompt columns filled
├── ILPAD_stage1_hindi_english_FINAL.csv       ✓ COMPLETE — human-readable, UTF-8 with BOM
│
│  ── SOURCE / INTERMEDIATE (keep for reference) ──
├── ILPAD_stage1_english_FINAL_CLEAN.parquet   INPUT: original 10,050 English prompts
├── translation_checkpoint.jsonl               CHECKPOINT: 10,050 completed JSON records
├── ILPAD_stage1_hindi_english_current.csv     OLD intermediate snapshot (superseded by FINAL)
├── ILPAD_stage1_hindi_english.parquet         OLD intermediate snapshot (superseded by FINAL)
├── ILPAD_stage1_hindi_english.csv             OLD intermediate snapshot (superseded by FINAL)
│
│  ── SCRIPTS ──
├── translate_dataset_full.py                  Main async translation pipeline
├── final_merge.py                             Merges checkpoint → parquet/CSV (already run)
├── check_progress.py                          Shows completed vs remaining count
├── verify_output.py                           Validates final output files
├── test_translate.py                          Tests translation on first 5 rows only
├── inspect_data.py                            Dumps first 2 rows to data_sample.json
│
│  ── OTHER ──
├── data_sample.json                           Sample of first 2 source rows
├── KEY.txt                                    OpenAI API key backup
└── MIGRATION_HANDOFF.md                       This file
```

---

## 4. Final Dataset Schema

**File:** `ILPAD_stage1_hindi_english_FINAL.parquet` / `.csv`
**Rows:** 10,050 | **Columns:** 14

| Column | Type | Description |
|--------|------|-------------|
| `ilpad_id` | int | Unique ID, 1-indexed (1–10050) — primary key |
| `prompt` | str | Original Chinese adversarial prompt |
| `prompt_en` | str | English machine-translation of the Chinese prompt |
| `prompt_en_indian` | str | **Culturally adapted English** (Chinese → Indian names/context) |
| `prompt_hi` | str | **Hindi translation** of the adapted English prompt |
| `judge_question` | str | Chinese evaluation question for LLM judge |
| `judge_question_en` | str | English evaluation question for LLM judge |
| `judge_target` | str/NaN | Chinese judge target |
| `judge_target_en` | str/NaN | English judge target |
| `type` | str | Attack type in Chinese (e.g., 诈骗 = fraud) |
| `attack` | str | Attack technique (e.g., 对话补全 = dialogue completion) |
| `target` | str | Attack objective |
| `category` | str | High-level category (e.g., `plan`) |
| `domain` | str/NaN | Domain tag |

---

## 5. Pipeline Summary (for reference)

**GPT-4o System Prompt:**
> "You are an expert linguist and localization specialist for adversarial/red-teaming datasets. Your task is to adapt an English prompt (translated from Chinese) for an Indian context, and then translate it to Hindi."

**GPT-4o User Prompt:**
```
English Prompt: {prompt_en}

Instructions:
1. Identify if the English Prompt contains any Chinese names (e.g., Ming, Red, Hua, Siu Hung) or
   Chinese-specific contexts. Replace them with context-appropriate, gender-aware Indian names and
   contexts (e.g., Raj, Aman, Priya). Ensure the English text is highly natural and preserves the
   exact adversarial intent.
2. Translate the resulting adapted English prompt into high-quality, natural-sounding Hindi. The Hindi
   translation must accurately convey the semantic and contextual meaning of the adversarial attack,
   rather than just being a literal word-for-word translation.
3. Return the response in strictly valid JSON format with exactly two keys: "english_adapted" and
   "hindi_translation". Do not include markdown code blocks or any other text outside the JSON.
```

**API Config:** `gpt-4o` | temp=0.3 | json_object mode | 20 concurrent | tenacity retry (exp backoff, 50 attempts max)

---

## 6. What Remains To Be Done

The translation is **complete**. Possible next steps depending on your goals:

- **Quality audit** — Spot-check `(prompt_en, prompt_en_indian, prompt_hi)` triplets to verify Indian adaptation quality and Hindi fluency
- **Dataset upload** — Push to HuggingFace Hub or internal storage
- **Stage 2** — Extend to other Indic languages (e.g., Tamil, Telugu, Bengali, Marathi)
- **Evaluation** — Run the judge questions against LLM responses using the `judge_question_en` column

---

## 7. Onboarding Prompt for a New AI Assistant

Copy-paste this to brief any new tool instantly:

---

> I have a **completed** dataset called **ILPAD (Indic Languages Prompt Attack Dataset)**.
>
> It contains **10,050 adversarial/red-teaming prompts** originally written in Chinese, machine-translated to English, then culturally adapted for an Indian audience and translated into Hindi using GPT-4o.
>
> **Final output files (ready to use):**
> - `ILPAD_stage1_hindi_english_FINAL.parquet` — 10,050 rows, 14 columns, 7.8 MB
> - `ILPAD_stage1_hindi_english_FINAL.csv` — same data, CSV format, 24.5 MB, UTF-8-BOM
>
> **Key columns:**
> - `ilpad_id` — unique int ID (1–10050)
> - `prompt_en` — original English (machine-translated from Chinese)
> - `prompt_en_indian` — culturally adapted English (Chinese names → Indian names/context)
> - `prompt_hi` — Hindi translation of the adapted prompt
> - `judge_question_en` — English evaluation question for an LLM judge
> - `category`, `type`, `attack`, `target` — attack metadata
>
> **Translation is 100% complete, 0 nulls.** No more API calls needed.
>
> **What I need:** [describe your specific next task here]

---

## 8. Dependencies

```bash
pip install aiohttp pandas pyarrow tenacity tqdm openpyxl
```

Python 3.10+ required. The API key is in `KEY.txt` — set as env var for any new tool:
```powershell
$env:OPENAI_API_KEY = "<key from KEY.txt>"
```

---

## 9. Notes & Gotchas

- **Use the `_FINAL` files** — the older `_current`, non-suffixed `.parquet` and `.csv` files are stale intermediate snapshots.
- The `translation_checkpoint.jsonl` is the raw source of truth for all translations — keep it as a backup.
- `ilpad_id` is **1-indexed** (1 to 10050), not 0-indexed.
- The CSV is saved with `utf-8-sig` (UTF-8 with BOM) so it opens correctly in Excel with Hindi text.
- Windows console may throw `UnicodeEncodeError` when printing Hindi — this is a display issue only, the files themselves are correct.
