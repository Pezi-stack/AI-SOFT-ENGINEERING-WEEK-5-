import os

import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns


DATA_PATH = "HH_Disability_District.csv"
FIG_DIR = "figures"


def load_data():
    return pd.read_csv(DATA_PATH, na_values=["NA"])


def plot_residence_boxplot(df: pd.DataFrame) -> None:
    sns.set_theme(style="whitegrid")
    melted = df.melt(
        value_vars=[
            "HH_Prevalence_Of_Any_Type_Of_Disability_Per_100000_Population_Person_Rural",
            "HH_Prevalence_Of_Any_Type_Of_Disability_Per_100000_Population_Person_Urban",
        ],
        var_name="Residence",
        value_name="Prevalence",
    ).assign(Residence=lambda d: d["Residence"].str.extract(r"(Rural|Urban)$"))

    plt.figure(figsize=(8, 5))
    sns.boxplot(data=melted, x="Residence", y="Prevalence", palette="pastel")
    plt.title("Disability Prevalence by Residence")
    plt.ylabel("Per 100,000 population")
    plt.tight_layout()
    plt.savefig(os.path.join(FIG_DIR, "residence_boxplot.png"), dpi=300)
    plt.close()


def plot_top_states(df: pd.DataFrame) -> None:
    numeric_cols = df.select_dtypes(include="number")
    state_avg = numeric_cols.join(df["State_Name"]).groupby("State_Name").mean()
    top_states = (
        state_avg["HH_Prevalence_Of_Any_Type_Of_Disability_Per_100000_Population_Person_Total"]
        .sort_values(ascending=False)
        .head(10)
        .sort_values()
    )

    plt.figure(figsize=(8, 5))
    sns.barplot(x=top_states.values, y=top_states.index, palette="viridis")
    plt.xlabel("Average Prevalence per 100,000")
    plt.ylabel("State")
    plt.title("Top 10 States by Average Disability Prevalence")
    plt.tight_layout()
    plt.savefig(os.path.join(FIG_DIR, "top_states_bar.png"), dpi=300)
    plt.close()


def draw_workflow_diagram() -> None:
    stages = [
        "Problem Definition",
        "Data Collection",
        "Preprocessing",
        "Feature Engineering",
        "Model Development",
        "Evaluation",
        "Deployment",
        "Monitoring",
    ]

    fig, ax = plt.subplots(figsize=(8, 6))
    ax.axis("off")

    for i, stage in enumerate(stages):
        y = 0.9 - i * 0.1
        rect = plt.Rectangle((0.2, y - 0.035), 0.6, 0.07, fill=False, linewidth=1.5)
        ax.add_patch(rect)
        ax.text(0.5, y, stage, ha="center", va="center", fontsize=11)
        if i < len(stages) - 1:
            ax.annotate(
                "",
                xy=(0.5, y - 0.07),
                xytext=(0.5, y - 0.035),
                arrowprops=dict(arrowstyle="-|>", lw=1.2),
            )

    ax.set_title("AI Development Workflow", fontsize=14)
    fig.savefig(os.path.join(FIG_DIR, "workflow_diagram.png"), dpi=300, bbox_inches="tight")
    plt.close(fig)


def main() -> None:
    os.makedirs(FIG_DIR, exist_ok=True)
    df = load_data()
    plot_residence_boxplot(df)
    plot_top_states(df)
    draw_workflow_diagram()
    print(f"Saved visuals to {FIG_DIR}/")


if __name__ == "__main__":
    main()
