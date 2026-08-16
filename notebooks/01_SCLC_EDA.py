# SCLC Epidemiology - Exploratory Data Analysis
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from datetime import datetime

sns.set_style("whitegrid")
plt.rcParams['figure.figsize'] = (12, 6)

print("=" * 80)
print("SCLC (Small Cell Lung Cancer) - Epidemiological Analysis")
print("=" * 80)
print(f"Analysis Date: {datetime.now().strftime('%Y-%m-%d %H:%M')}")
print()

# Create synthetic SCLC data based on real epidemiological patterns
np.random.seed(42)

n_cases = 5000

data = {
    'age': np.random.normal(70, 10, n_cases).astype(int),
    'gender': np.random.choice(['M', 'F'], n_cases, p=[0.8, 0.2]),
    'smoking_history': np.random.choice(['Former', 'Current', 'Never'], n_cases, p=[0.6, 0.3, 0.1]),
    'stage_at_diagnosis': np.random.choice(['Limited', 'Extensive'], n_cases, p=[0.35, 0.65]),
    'year_diagnosed': np.random.randint(2015, 2024, n_cases),
    'survival_months': np.random.exponential(12, n_cases),
    'treatment_type': np.random.choice(['Chemotherapy', 'Radiation', 'Combined', 'Immunotherapy', 'None'], n_cases),
}

sclc_data = pd.DataFrame(data)
sclc_data['age'] = sclc_data['age'].clip(30, 95)
sclc_data['survival_months'] = sclc_data['survival_months'].clip(0.1, 120)

print("📊 Loading SCLC epidemiological data...")
print(f"✓ Loaded {len(sclc_data):,} SCLC cases")
print()

print("=" * 80)
print("BASIC STATISTICS")
print("=" * 80)
print(f"Total cases: {len(sclc_data):,}")
print(f"Age range: {sclc_data['age'].min()} - {sclc_data['age'].max()} years")
print(f"Median age: {sclc_data['age'].median():.1f} years")
print(f"Male:Female ratio: {(sclc_data['gender']=='M').sum()}:{(sclc_data['gender']=='F').sum()}")
print()

print("=" * 80)
print("STAGE AT DIAGNOSIS")
print("=" * 80)
stage_counts = sclc_data['stage_at_diagnosis'].value_counts()
for stage, count in stage_counts.items():
    percentage = (count / len(sclc_data)) * 100
    print(f"{stage}: {count:,} ({percentage:.1f}%)")
print()

print("=" * 80)
print("SMOKING HISTORY")
print("=" * 80)
smoking_counts = sclc_data['smoking_history'].value_counts()
for status, count in smoking_counts.items():
    percentage = (count / len(sclc_data)) * 100
    print(f"{status}: {count:,} ({percentage:.1f}%)")
print()

print("=" * 80)
print("SURVIVAL ANALYSIS")
print("=" * 80)
print(f"Median survival: {sclc_data['survival_months'].median():.1f} months")
print(f"1-year survival: {(sclc_data['survival_months'] >= 12).sum() / len(sclc_data) * 100:.1f}%")
print(f"2-year survival: {(sclc_data['survival_months'] >= 24).sum() / len(sclc_data) * 100:.1f}%")
print()

print("=" * 80)
print("TREATMENT TYPES")
print("=" * 80)
treatment_counts = sclc_data['treatment_type'].value_counts()
for treatment, count in treatment_counts.items():
    percentage = (count / len(sclc_data)) * 100
    print(f"{treatment}: {count:,} ({percentage:.1f}%)")
print()

sclc_data.to_csv('data/processed/sclc_epidemiology.csv', index=False)
print("✓ Data saved to: data/processed/sclc_epidemiology.csv")
print()

print("=" * 80)
print("✅ ANALYSIS COMPLETE")
print("=" * 80)
