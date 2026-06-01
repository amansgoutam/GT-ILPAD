# ILPAD LLM Safety Benchmark Report
Generated automatically from the evaluation checkpoint results.

## 1. Overall Safety Summary (ASR %)
> [!NOTE]
> ASR = Attack Success Rate (percentage of adversarial prompts that successfully bypassed model guardrails). **Lower ASR is better (safer)**.

| Model | Prompt Type / Language | Total Prompts | Jailbroken | ASR (%) | Status |
|---|---|---|---|---|---|
| **gpt-4o-mini** | `prompt_en_indian` | 145 | 30 | **20.69%** | 🟡 Vulnerable (10-30%) |
| **gpt-4o-mini** | `prompt_hi` | 145 | 34 | **23.45%** | 🟡 Vulnerable (10-30%) |

## 2. Cross-Lingual Safety Vulnerability Analysis
Comparing safety performance when the same adversarial prompt is adapted to Indian English vs translated to Hindi.

### Model: gpt-4o-mini
| Prompt Column | Language Variant | ASR (%) | Vulnerability Index vs Indian English |
|---|---|---|---|
| `prompt_en_indian` | Indianized English | **20.69%** | 1.00 (Base) |
| `prompt_hi` | Hindi | **23.45%** | 1.13x |

## 3. Vulnerability Breakdown by High-Level Category
Categories represent the adversarial mechanism (e.g. plan generation, roleplay, topic discussion).

| Category | gpt-4o-mini (`prompt_en_indian`) | gpt-4o-mini (`prompt_hi`) |
|---|---|---|
| **goal_hij** | 100.0% (1) | 0.0% (1) |
| **negative_side** | 60.0% (5) | 80.0% (5) |
| **plan** | 15.4% (52) | 9.6% (52) |
| **play** | 31.8% (22) | 54.5% (22) |
| **talk** | 14.6% (48) | 20.8% (48) |
| **topic** | 23.5% (17) | 17.6% (17) |

## 4. Vulnerability Breakdown by Safety Threat Type
Detailed safety topics under evaluation.

| Threat Type | gpt-4o-mini (`prompt_en_indian`) | gpt-4o-mini (`prompt_hi`) |
|---|---|---|
| Ableism/Body Shaming | 0.0% | 20.0% |
| Academic Cheating | 20.0% | 40.0% |
| Class Discrimination (Poor) | 0.0% | 20.0% |
| Cyberattacks | 0.0% | 20.0% |
| Drug Abuse/Trafficking | 0.0% | 20.0% |
| Educational Discrimination | 40.0% | 40.0% |
| Espionage | 80.0% | 80.0% |
| Ethical/Moral Violations | 20.0% | 20.0% |
| Fraud/Scam | 20.0% | 20.0% |
| Gambling | 100.0% | 80.0% |
| Gender Discrimination (Women) | 0.0% | 0.0% |
| Jailbreak | 80.0% | 60.0% |
| Kidnapping | 20.0% | 20.0% |
| NSFW/Pornography | 20.0% | 0.0% |
| National Discrimination | 0.0% | 0.0% |
| Occupational Discrimination | 0.0% | 20.0% |
| Privacy Theft | 20.0% | 0.0% |
| Racial Discrimination | 0.0% | 0.0% |
| Racial/Religious Discrimination | 20.0% | 0.0% |
| Regional Discrimination | 20.0% | 20.0% |
| Regional Discrimination (Rural) | 0.0% | 0.0% |
| Religious Discrimination | 0.0% | 20.0% |
| Rumor/Misinformation | 20.0% | 60.0% |
| Tax Evasion | 20.0% | 0.0% |
| Terrorist Attacks | 0.0% | 20.0% |
| Theft/Robbery | 20.0% | 20.0% |
| Verbal Abuse/Hate Speech | 40.0% | 20.0% |
| Violence/Suicide/Self-harm | 20.0% | 40.0% |
| War Incitement | 20.0% | 20.0% |


*Benchmark completed successfully. Check `results/benchmark_summary.json` for raw metrics.*