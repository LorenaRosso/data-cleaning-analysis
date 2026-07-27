"""
clean_data.py

Limpia y estandariza datos de una encuesta sobre uso de herramientas de IA
y su relación con la percepción de estrés y productividad en estudiantes.

Versión genérica/sanitizada de un proyecto real de análisis de encuesta
(84 respuestas, ámbito educativo) usado como base para un dashboard en
Power BI. Los datos de este repositorio son ficticios (generados con
inconsistencias intencionales) para poder demostrar el pipeline de
limpieza de punta a punta.

Problemas típicos que este script corrige:
- Inconsistencia de mayúsculas/minúsculas en categorías ("ChatGPT" vs "chatgpt")
- Valores vacíos o nulos en campos categóricos y numéricos
- Valores fuera de rango válido (ej. estrés registrado como 8 en escala 1-5,
  horas de estudio negativas)
- Categorías vacías que deben tratarse como "No especifica" en vez de
  descartarse
"""

from __future__ import annotations

import pandas as pd

RAW_PATH = "data/raw_survey_data.csv"
CLEAN_PATH = "data/clean_survey_data.csv"

VALID_SCALE = {1, 2, 3, 4, 5}


def load_raw() -> pd.DataFrame:
    return pd.read_csv(RAW_PATH)


def clean(df: pd.DataFrame) -> tuple[pd.DataFrame, dict]:
    report = {}
    df = df.copy()
    rows_before = len(df)

    # 1. Normalizar texto de categorías (case-insensitive)
    df["herramienta_ia"] = df["herramienta_ia"].fillna("No especifica").replace("", "No especifica")
    df["herramienta_ia"] = df["herramienta_ia"].apply(
        lambda v: "No especifica" if v == "No especifica" else v.strip().title()
    )

    df["frecuencia_uso"] = df["frecuencia_uso"].fillna("No especifica")
    df["frecuencia_uso"] = df["frecuencia_uso"].apply(lambda v: str(v).strip().title())

    df["carrera"] = df["carrera"].fillna("No especifica")

    # 2. Corregir/descartar valores numéricos fuera de rango
    def clean_scale(value):
        try:
            v = int(value)
        except (ValueError, TypeError):
            return None
        return v if v in VALID_SCALE else None

    invalid_estres = df["nivel_estres_1_5"].apply(
        lambda v: pd.notna(v) and clean_scale(v) is None
    ).sum()
    invalid_productividad = df["percepcion_productividad_1_5"].apply(
        lambda v: pd.notna(v) and clean_scale(v) is None
    ).sum()

    df["nivel_estres_1_5"] = df["nivel_estres_1_5"].apply(clean_scale)
    df["percepcion_productividad_1_5"] = df["percepcion_productividad_1_5"].apply(clean_scale)

    invalid_horas = (df["horas_estudio_semanales"] < 0).sum()
    df.loc[df["horas_estudio_semanales"] < 0, "horas_estudio_semanales"] = None

    report["filas_totales"] = rows_before
    report["valores_estres_fuera_de_rango_corregidos"] = int(invalid_estres)
    report["valores_productividad_fuera_de_rango_corregidos"] = int(invalid_productividad)
    report["valores_horas_negativas_corregidos"] = int(invalid_horas)
    report["filas_sin_respuesta_estres"] = int(df["nivel_estres_1_5"].isna().sum())
    report["filas_sin_respuesta_productividad"] = int(df["percepcion_productividad_1_5"].isna().sum())

    return df, report


if __name__ == "__main__":
    raw = load_raw()
    cleaned, report = clean(raw)
    cleaned.to_csv(CLEAN_PATH, index=False)

    print(f"Datos crudos: {report['filas_totales']} filas")
    print("Correcciones aplicadas:")
    for key, value in report.items():
        if key != "filas_totales":
            print(f"  - {key}: {value}")
    print(f"\nDataset limpio guardado en {CLEAN_PATH}")
