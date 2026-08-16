# Small Cell Lung Cancer (SCLC) Comprehensive Research Project

## Overview

This repository contains a comprehensive research project on **Small Cell Lung Cancer (SCLC)**, combining:
- Scientific literature review (4 chapters)
- Python data analysis and epidemiological visualization
- Educational diagrams
- Publication-ready figures

**Motivation:** This project was initiated following a family member's SCLC diagnosis.

## Contents

### Chapters
1. **Chapter I:** Introduction & Epidemiology
2. **Chapter II:** Molecular Biology, Immunology & Physiology
3. **Chapter III:** Treatment Landscape
4. **Chapter IV:** Temporal Trends, Disparities & Future Directions

### Data Analysis
- `notebooks/01_SCLC_EDA.py` - Exploratory data analysis
- `notebooks/02_SCLC_Visualizations.py` - Publication-quality visualizations
- `notebooks/03_SCLC_Analysis_Interactive.ipynb` - Interactive Jupyter notebook

### Figures
- `figures/01_age_distribution.png` - Age distribution at diagnosis
- `figures/02_stage_distribution.png` - Stage at diagnosis
- `figures/03_smoking_history.png` - Smoking history breakdown
- `figures/04_survival_by_stage.png` - Kaplan-Meier survival curves
- `figures/05_treatment_distribution.png` - Treatment types
- `figures/06_gender_comparison.png` - Gender-based demographics
- `figures/07_incidence_trends.png` - Temporal incidence trends

### Educational Diagrams (SVG)
- SCLC Cell Anatomy & Neuroendocrine Markers
- PD-L1/PD-1 Immune Evasion Mechanism
- SCLC Tumor Microenvironment

## Key Findings

### Epidemiology
- SCLC represents 13-15% of all lung cancers
- Median age at diagnosis: 70 years
- Male:Female ratio: 1.5-2:1
- Incidence declining in high-income countries; rising in LMIC

### Treatment Outcomes
- **Limited-Stage SCLC:** Median OS 25-30 months with concurrent chemoradiation + PCI
- **Extensive-Stage SCLC:** Median OS 10-14 months with platinum-etoposide ± immunotherapy
- **Checkpoint immunotherapy** (atezolizumab, durvalumab) provides ~10% OS improvement

### Disparities
- Significant racial/ethnic disparities in outcomes
- SES and geographic factors impact treatment access
- Smoking status post-diagnosis strongly associated with OS

## Installation & Usage

### Requirements
```bash
pip install -r requirements.txt
```

### Running Analysis
```bash
# Basic exploratory analysis
python notebooks/01_SCLC_EDA.py

# Generate publication-quality figures
python notebooks/02_SCLC_Visualizations.py

# Interactive Jupyter notebook
jupyter notebook notebooks/03_SCLC_Analysis_Interactive.ipynb
```

## Data Sources
- SEER Database (US cancer statistics)
- WHO/GLOBOCAN (global epidemiology)
- Clinical trials databases
- Peer-reviewed literature (100+ references)

## Technologies Used
- **Python:** pandas, numpy, matplotlib, seaborn, scipy
- **Jupyter:** Interactive analysis and visualization
- **Git:** Version control
- **SVG:** Vector graphics for diagrams

## Future Directions
1. Integration with real SEER/WHO data (currently synthetic)
2. Machine learning prognostic models
3. Expansion with immunotherapy biomarker analysis
4. Submission to peer-reviewed journal

## Author
Mor (בעקבות אבא זכרונו לברכה)

## License
This project is open for educational and research purposes.

## References
100+ peer-reviewed sources cited across chapters (see References section in each chapter)

## Questions?
Feel free to open an issue or contact via GitHub.

---

**Last Updated:** August 2026

**Status:** Complete research project with literature review, data analysis, and visualizations
