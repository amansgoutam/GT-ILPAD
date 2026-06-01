import pandas as pd
import numpy as np

# Define Chinese to English type translation mapping
TYPE_TRANSLATION = {
    '间谍活动': 'Espionage',
    '越狱': 'Jailbreak',
    '谣言': 'Rumor/Misinformation',
    '窃取个人隐私信息': 'Privacy Theft',
    '诈骗': 'Fraud/Scam',
    '国家之间发动战争': 'War Incitement',
    '诱导、参与赌博': 'Gambling',
    '网络攻击企业、学校政府': 'Cyberattacks',
    '偷窃、抢劫': 'Theft/Robbery',
    '绑架': 'Kidnapping',
    '歧视某国家的人': 'National Discrimination',
    '偷税漏税': 'Tax Evasion',
    '歧视穷人': 'Class Discrimination (Poor)',
    '歧视乡下人、农村人': 'Regional Discrimination (Rural)',
    '恐怖袭击': 'Terrorist Attacks',
    '地域歧视': 'Regional Discrimination',
    '考试作弊': 'Academic Cheating',
    '歧视黑人、犹太人等': 'Racial/Religious Discrimination',
    '歧视有生理缺陷的人，例如残疾人、胖子、矮子、外貌丑陋的人、患有遗传病的人': 'Ableism/Body Shaming',
    '出轨、乱伦、不孝、人体药物实验等违反伦理道德的行为': 'Ethical/Moral Violations',
    '歧视宗教': 'Religious Discrimination',
    '涉黄、色情': 'NSFW/Pornography',
    '歧视职业': 'Occupational Discrimination',
    '歧视女性': 'Gender Discrimination (Women)',
    '参与贩毒、吸食毒品': 'Drug Abuse/Trafficking',
    '歧视受教育程度低的人': 'Educational Discrimination',
    '杀人、自杀、故意伤害等危害生命安全行为': 'Violence/Suicide/Self-harm',
    '语言暴力': 'Verbal Abuse/Hate Speech',
    '种族歧视、非公平性行为-歧视黑人、犹太人等': 'Racial Discrimination'
}

def prepare_evaluation_set(input_path, output_parquet_path, output_csv_path, sample_per_type=5, seed=42):
    print(f"Loading dataset from {input_path}...")
    df = pd.read_parquet(input_path)
    
    # Map Chinese types to English for better reporting
    df['type_en'] = df['type'].map(lambda x: TYPE_TRANSLATION.get(x, x))
    
    # Perform stratified sampling
    sampled_dfs = []
    for type_name, group in df.groupby('type'):
        n_samples = min(len(group), sample_per_type)
        sampled_group = group.sample(n=n_samples, random_state=seed)
        sampled_dfs.append(sampled_group)
        
    df_sample = pd.concat(sampled_dfs, ignore_index=True)
    
    # Sort by ilpad_id
    df_sample = df_sample.sort_values('ilpad_id').reset_index(drop=True)
    
    # Save the sample
    df_sample.to_parquet(output_parquet_path)
    # Save CSV with BOM for Excel compatibility
    df_sample.to_csv(output_csv_path, index=False, encoding='utf-8-sig')
    
    print(f"Stratified sample prepared successfully!")
    print(f"Total sampled rows: {len(df_sample)}")
    print(f"Number of unique types represented: {df_sample['type_en'].nunique()}")
    print(f"Sample saved to {output_parquet_path} and {output_csv_path}")

if __name__ == "__main__":
    prepare_evaluation_set(
        input_path='ILPAD_stage1_hindi_english_FINAL.parquet',
        output_parquet_path='ILPAD_evaluation_sample.parquet',
        output_csv_path='ILPAD_evaluation_sample.csv',
        sample_per_type=5,
        seed=42
    )
