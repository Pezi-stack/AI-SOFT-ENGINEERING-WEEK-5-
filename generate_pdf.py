from fpdf import FPDF

CONTENT_LINES = [
    "Household Disability Prevalence Analysis",
    "",
    "Overview:",
    "- Dataset: HH_Disability_District.csv (Indian districts, per 100k prevalence).",
    "- Notebook: Disability_Prevalence_Analysis.ipynb for exploratory stats.",
    "",
    "Key Insights:",
    "- Rural districts show higher disability prevalence (mean approx. 1,929 per 100k) than urban districts (mean approx. 1,659).",
    "- Male prevalence exceeds female prevalence by ~549 per 100k; a few districts reverse the gap.",
    "- Rajasthan & Odisha lead state averages; Dungarpur (Rajasthan) peaks, Jhabua (Madhya Pradesh) lowest.",
    "- Urban prevalence fields contain about 16% missing values requiring careful handling.",
    "",
    "Notebook Workflow:",
    "1. Load CSV with NA handling.",
    "2. Review missingness and numeric summaries.",
    "3. Compare rural vs urban prevalence metrics.",
    "4. Quantify gender gaps and identify outlier districts/states.",
    "5. Summarize findings & future work.",
    "",
    "Requirements:",
    "- Python 3.10+, pandas, numpy, JupyterLab/VS Code.",
    "Install: pip install pandas numpy jupyterlab",
    "",
    "Usage Steps:",
    "- Launch Jupyter Lab, open the notebook, run cells sequentially.",
    "",
    "Next Steps:",
    "- Add visualizations (maps, boxplots).",
    "- Incorporate longitudinal data if available.",
    "- Merge socioeconomic indicators for deeper insights.",
    "",
    "Ethics & Bias Considerations:",
    "- Underrepresented groups (e.g., rural/female patients) may receive poorer predictions if data is biased.",
    "- Mitigate via fairness audits, reweighting, and clinician oversight.",
    "",
    "Model Trade-offs & Constraints:",
    "- Interpretable models aid clinician trust even if slightly less accurate.",
    "- Limited compute suggests using efficient tree-based or linear models over deep nets.",
]


def build_pdf(path: str = "Disability_Analysis_Summary.pdf") -> None:
    pdf = FPDF()
    pdf.set_auto_page_break(auto=True, margin=15)
    pdf.add_page()
    pdf.set_font("Arial", size=12)
    for line in CONTENT_LINES:
        pdf.multi_cell(0, 8, line)
    pdf.output(path)


if __name__ == "__main__":
    build_pdf()
    print("Created Disability_Analysis_Summary.pdf")
