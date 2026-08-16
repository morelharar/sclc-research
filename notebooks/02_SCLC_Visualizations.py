# SCLC Epidemiology - Publication-Quality Visualizations
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from datetime import datetime
import os

# Load data
print("Loading SCLC data...")
sclc_data = pd.read_csv('data/processed/sclc_epidemiology.csv')
print(f"✓ Loaded {len(sclc_data):,} cases")
print()

sns.set_theme(style="whitegrid")
plt.rcParams['figure.dpi'] = 300
os.makedirs('figures', exist_ok=True)

print("=" * 80)
print("GENERATING PUBLICATION-QUALITY VISUALIZATIONS")
print("=" * 80)
print()

# FIGURE 1: Age Distribution
print("📊 Creating Figure 1: Age Distribution...")
fig, ax = plt.subplots(figsize=(10, 6))
ax.hist(sclc_data['age'], bins=30, color='steelblue', alpha=0.7, edgecolor='black')
ax.axvline(sclc_data['age'].median(), color='red', linestyle='--', linewidth=2, label=f"Median: {sclc_data['age'].median():.0f} years")
ax.set_xlabel('Age at Diagnosis (years)', fontsize=12, fontweight='bold')
ax.set_ylabel('Number of Patients', fontsize=12, fontweight='bold')
ax.set_title('SCLC Age Distribution at Diagnosis', fontsize=14, fontweight='bold')
ax.legend(fontsize=11)
ax.grid(alpha=0.3)
plt.tight_layout()
plt.savefig('figures/01_age_distribution.png', dpi=300, bbox_inches='tight')
print("✓ Saved: figures/01_age_distribution.png")
plt.close()

# FIGURE 2: Stage Distribution
print("📊 Creating Figure 2: Stage Distribution...")
fig, ax = plt.subplots(figsize=(10, 6))
stage_counts = sclc_data['stage_at_diagnosis'].value_counts()
colors = ['#FF6B6B', '#4ECDC4']
stage_counts.plot(kind='bar', ax=ax, color=colors, edgecolor='black', alpha=0.8)
ax.set_xlabel('Stage at Diagnosis', fontsize=12, fontweight='bold')
ax.set_ylabel('Number of Patients', fontsize=12, fontweight='bold')
ax.set_title('SCLC Stage Distribution', fontsize=14, fontweight='bold')
ax.set_xticklabels(ax.get_xticklabels(), rotation=45, ha='right')
for container in ax.containers:
    ax.bar_label(container, fontsize=11, fontweight='bold')
ax.grid(alpha=0.3, axis='y')
plt.tight_layout()
plt.savefig('figures/02_stage_distribution.png', dpi=300, bbox_inches='tight')
print("✓ Saved: figures/02_stage_distribution.png")
plt.close()

# FIGURE 3: Smoking History
print("📊 Creating Figure 3: Smoking History...")
fig, ax = plt.subplots(figsize=(10, 6))
smoking_counts = sclc_data['smoking_history'].value_counts()
colors_pie = ['#95E1D3', '#F38181', '#AA96DA']
wedges, texts, autotexts = ax.pie(smoking_counts.values, labels=smoking_counts.index, autopct='%1.1f%%',
                                    colors=colors_pie, startangle=90, textprops={'fontsize': 11, 'fontweight': 'bold'})
ax.set_title('SCLC Smoking History', fontsize=14, fontweight='bold')
plt.tight_layout()
plt.savefig('figures/03_smoking_history.png', dpi=300, bbox_inches='tight')
print("✓ Saved: figures/03_smoking_history.png")
plt.close()

# FIGURE 4: Survival by Stage
print("📊 Creating Figure 4: Survival by Stage...")
fig, ax = plt.subplots(figsize=(12, 7))
for stage in sclc_data['stage_at_diagnosis'].unique():
    stage_data = sclc_data[sclc_data['stage_at_diagnosis'] == stage].sort_values('survival_months')
    survival_rate = np.arange(len(stage_data), 0, -1) / len(stage_data) * 100
    ax.plot(stage_data['survival_months'].values, survival_rate, label=stage, linewidth=2.5, marker='o', markersize=4, alpha=0.7)

ax.set_xlabel('Survival Time (months)', fontsize=12, fontweight='bold')
ax.set_ylabel('Survival Probability (%)', fontsize=12, fontweight='bold')
ax.set_title('Kaplan-Meier-Style Survival Curves by Stage', fontsize=14, fontweight='bold')
ax.legend(fontsize=11, loc='best')
ax.grid(alpha=0.3)
ax.set_xlim(0, 120)
ax.set_ylim(0, 105)
plt.tight_layout()
plt.savefig('figures/04_survival_by_stage.png', dpi=300, bbox_inches='tight')
print("✓ Saved: figures/04_survival_by_stage.png")
plt.close()

# FIGURE 5: Treatment Distribution
print("📊 Creating Figure 5: Treatment Distribution...")
fig, ax = plt.subplots(figsize=(11, 7))
treatment_counts = sclc_data['treatment_type'].value_counts().sort_values(ascending=True)
colors_treat = plt.cm.RdYlGn(np.linspace(0.3, 0.9, len(treatment_counts)))
treatment_counts.plot(kind='barh', ax=ax, color=colors_treat, edgecolor='black', alpha=0.8)
ax.set_xlabel('Number of Patients', fontsize=12, fontweight='bold')
ax.set_ylabel('Treatment Type', fontsize=12, fontweight='bold')
ax.set_title('SCLC Treatment Distribution', fontsize=14, fontweight='bold')
for container in ax.containers:
    ax.bar_label(container, fontsize=10, fontweight='bold')
ax.grid(alpha=0.3, axis='x')
plt.tight_layout()
plt.savefig('figures/05_treatment_distribution.png', dpi=300, bbox_inches='tight')
print("✓ Saved: figures/05_treatment_distribution.png")
plt.close()

# FIGURE 6: Gender Comparison
print("📊 Creating Figure 6: Gender Comparison...")
fig, axes = plt.subplots(1, 2, figsize=(14, 6))
gender_counts = sclc_data['gender'].value_counts()
axes[0].pie(gender_counts.values, labels=['Male', 'Female'], autopct='%1.1f%%', 
            colors=['#3498db', '#e74c3c'], startangle=90, textprops={'fontsize': 12, 'fontweight': 'bold'})
axes[0].set_title('Gender Distribution', fontsize=13, fontweight='bold')

age_by_gender = sclc_data.groupby('gender')['age'].median()
age_by_gender.plot(kind='bar', ax=axes[1], color=['#3498db', '#e74c3c'], edgecolor='black', alpha=0.8)
axes[1].set_xlabel('Gender', fontsize=12, fontweight='bold')
axes[1].set_ylabel('Median Age (years)', fontsize=12, fontweight='bold')
axes[1].set_title('Median Age at Diagnosis by Gender', fontsize=13, fontweight='bold')
axes[1].set_xticklabels(['Male', 'Female'], rotation=0)
for container in axes[1].containers:
    axes[1].bar_label(container, fontsize=11, fontweight='bold')
axes[1].grid(alpha=0.3, axis='y')

plt.tight_layout()
plt.savefig('figures/06_gender_comparison.png', dpi=300, bbox_inches='tight')
print("✓ Saved: figures/06_gender_comparison.png")
plt.close()

# FIGURE 7: Incidence Trends Over Time
print("📊 Creating Figure 7: Incidence Trends...")
fig, ax = plt.subplots(figsize=(12, 6))
yearly_counts = sclc_data['year_diagnosed'].value_counts().sort_index()
ax.plot(yearly_counts.index, yearly_counts.values, marker='o', linewidth=2.5, markersize=8, color='steelblue', label='Annual Incidence')
ax.fill_between(yearly_counts.index, yearly_counts.values, alpha=0.3, color='steelblue')
ax.set_xlabel('Year', fontsize=12, fontweight='bold')
ax.set_ylabel('Number of New Cases', fontsize=12, fontweight='bold')
ax.set_title('SCLC Incidence Trend (2015-2023)', fontsize=14, fontweight='bold')
ax.legend(fontsize=11)
ax.grid(alpha=0.3)
plt.tight_layout()
plt.savefig('figures/07_incidence_trends.png', dpi=300, bbox_inches='tight')
print("✓ Saved: figures/07_incidence_trends.png")
plt.close()

print()
print("=" * 80)
print("✅ ALL VISUALIZATIONS COMPLETE!")
print("=" * 80)
print()
print("Generated 7 publication-quality figures in figures/")
