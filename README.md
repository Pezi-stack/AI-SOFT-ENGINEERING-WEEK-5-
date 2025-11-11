# https://drive.google.com/file/d/1W05rvb2tErAi1vMBO5gNnUhATwTEBSCO/view?usp=sharing
# Household Disability Prevalence Analysis

This project analyzes household disability prevalence rates per 100,000 population across Indian districts using `HH_Disability_District.csv`. The companion notebook `Disability_Prevalence_Analysis.ipynb` provides exploratory statistics highlighting rural-urban differences, gender disparities, state-level averages, and district outliers.

## Repository Contents

- `HH_Disability_District.csv` – Dataset containing disability prevalence metrics segmented by geography, gender, and rural/urban residency.
- `Disability_Prevalence_Analysis.ipynb` – Jupyter notebook that loads the dataset, computes descriptive statistics, and summarizes insights.
- `Disability_Analysis_Summary.pdf` – Generated PDF summarizing findings, ethics/bias considerations, and workflow trade-offs.
- `generate_pdf.py` – Helper script used to create the PDF report.

## Key Insights

- Rural districts show higher disability prevalence (mean approx. 1,929 per 100k) than urban districts (mean approx. 1,659 per 100k).
- Male prevalence exceeds female prevalence by an average of ~549 per 100k, with a few districts reversing the gap.
- Rajasthan and Odisha exhibit the highest average prevalence levels; Dungarpur (Rajasthan) and Jhabua (Madhya Pradesh) illustrate extreme district-level variation.
- Approximately 16% of urban prevalence entries are missing, requiring imputation or alternate handling for downstream modeling.

## Notebook Workflow

1. Load the dataset with NA handling for missing values.
2. Inspect column-wise missingness and numeric summary statistics.
3. Compare rural versus urban prevalence measures.
4. Quantify gender gaps and highlight notable districts/states.
5. Document findings and considerations for further analysis.

## Reflection

- **Challenges**: Addressing missing urban entries and potential demographic bias proved most difficult; ensuring fair representation demanded careful analysis and documentation.
- **Improvements**: With additional time, the workflow would incorporate automated fairness diagnostics, geo-visualizations, socioeconomic joins, and stronger data-versioning/monitoring practices.

## AI Development Workflow Diagram

```
Problem Definition
    ↓
Data Collection
    ↓
Data Understanding & Preprocessing
    ↓
Feature Engineering
    ↓
Model Development & Hyperparameter Tuning
    ↓
Evaluation (metrics, bias checks)
    ↓
Deployment Integration
    ↓
Monitoring & Maintenance (drift, feedback)
```

## Requirements

- Python 3.10+
- pandas
- numpy
- JupyterLab or VS Code with Jupyter support
- fpdf (for PDF generation)

Install dependencies with:

```bash
pip install pandas numpy jupyterlab fpdf
```

## Usage

1. Launch Jupyter:
    ```bash
    jupyter lab
    ```
2. Open `Disability_Prevalence_Analysis.ipynb` and run cells sequentially to reproduce the analysis.
3. (Optional) Run `python generate_pdf.py` to regenerate `Disability_Analysis_Summary.pdf`.

## Next Steps

- Extend analysis with visualizations (e.g., choropleth maps, boxplots).
- Explore time-series trends if longitudinal data becomes available.
- Integrate socioeconomic indicators to examine correlates of disability prevalence.

## Contact

For questions or collaboration opportunities, feel free to reach out to the project maintainer.

## Visuals

- `figures/residence_boxplot.png` – Boxplot comparing rural and urban disability prevalence.
- `figures/top_states_bar.png` – Bar chart of the top ten states by average prevalence.
- `figures/workflow_diagram.png` – Flowchart illustrating the AI development workflow.

