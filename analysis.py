"""
analysis.py

Analiza la relación entre uso de herramientas de IA, nivel de estrés
y percepción de productividad, a partir del dataset ya limpio
(clean_data.py). Genera métricas resumen y gráficos exploratorios.

Corré primero clean_data.py para generar data/clean_survey_data.csv.
"""

import matplotlib

matplotlib.use("Agg")  # para poder correr sin entorno gráfico
import matplotlib.pyplot as plt
import pandas as pd

CLEAN_PATH = "data/clean_survey_data.csv"


def load_clean() -> pd.DataFrame:
    return pd.read_csv(CLEAN_PATH)


def summary_metrics(df: pd.DataFrame) -> pd.DataFrame:
    """Métricas por herramienta de IA: cantidad de respuestas, estrés y
    productividad promedio. Análogo a las medidas DAX del dashboard original."""
    summary = (
        df.groupby("herramienta_ia")
        .agg(
            respuestas=("id_encuesta", "count"),
            estres_promedio=("nivel_estres_1_5", "mean"),
            productividad_promedio=("percepcion_productividad_1_5", "mean"),
        )
        .round(2)
        .sort_values("respuestas", ascending=False)
    )
    return summary


def plot_stress_vs_tool(df: pd.DataFrame, output_path: str):
    summary = df.groupby("herramienta_ia")["nivel_estres_1_5"].mean().sort_values()
    fig, ax = plt.subplots(figsize=(8, 5))
    summary.plot(kind="barh", ax=ax, color="#B0704F")
    ax.set_xlabel("Nivel de estrés promedio (1-5)")
    ax.set_ylabel("Herramienta de IA")
    ax.set_title("Estrés promedio por herramienta de IA utilizada")
    fig.tight_layout()
    fig.savefig(output_path, dpi=150)
    plt.close(fig)


def plot_usage_frequency(df: pd.DataFrame, output_path: str):
    counts = df["frecuencia_uso"].value_counts()
    fig, ax = plt.subplots(figsize=(6, 6))
    counts.plot(kind="pie", ax=ax, autopct="%1.0f%%", colors=["#B0704F", "#8A9A5B", "#D9C2A6", "#5C6B47", "#C9B8A8"])
    ax.set_ylabel("")
    ax.set_title("Frecuencia de uso de herramientas de IA")
    fig.tight_layout()
    fig.savefig(output_path, dpi=150)
    plt.close(fig)


if __name__ == "__main__":
    df = load_clean()

    summary = summary_metrics(df)
    print("Resumen por herramienta de IA:\n")
    print(summary)

    summary.to_csv("output_summary.csv")
    plot_stress_vs_tool(df, "stress_by_tool.png")
    plot_usage_frequency(df, "usage_frequency.png")

    print("\nArchivos generados: output_summary.csv, stress_by_tool.png, usage_frequency.png")
