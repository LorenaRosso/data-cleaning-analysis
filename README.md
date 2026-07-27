# Data Cleaning & Analysis

Pipeline en Python (pandas) que limpia una encuesta con datos "sucios"
(categorías inconsistentes, valores nulos, valores fuera de rango) y genera
métricas y visualizaciones exploratorias sobre la relación entre uso de
herramientas de IA, estrés y productividad percibida.

> Este repositorio es una versión genérica y sanitizada de un proyecto real:
> un dashboard en Power BI construido sobre una encuesta a 84 estudiantes
> sobre uso de IA y su relación con productividad/estrés, para un trabajo
> grupal académico (IFTS N°18). Acá se reproduce la misma lógica de
> limpieza y las mismas métricas, pero en Python puro, con datos ficticios
> generados con inconsistencias intencionales para poder mostrar el
> pipeline completo.

## Qué hace

**`clean_data.py`**
- Normaliza categorías con inconsistencias de mayúsculas/minúsculas
  (`"ChatGPT"` / `"chatgpt"` → `"Chatgpt"`).
- Trata valores vacíos como categoría explícita (`"No especifica"`) en vez
  de descartar la fila.
- Detecta y corrige valores numéricos fuera de rango válido (ej. una
  respuesta de estrés registrada como `8` en una escala de 1 a 5, o horas
  de estudio negativas).
- Genera un reporte cuantificado de cada corrección aplicada.

**`analysis.py`**
- Calcula métricas resumen por herramienta de IA: cantidad de respuestas,
  estrés promedio, productividad promedio (equivalente a las medidas DAX
  del dashboard original).
- Genera dos gráficos exploratorios: estrés promedio por herramienta, y
  distribución de frecuencia de uso.

## Resultado de ejemplo

![Estrés promedio por herramienta](stress_by_tool.png)
![Frecuencia de uso](usage_frequency.png)

## Uso

```bash
pip install -r requirements.txt

python clean_data.py    # genera data/clean_survey_data.csv + reporte de correcciones
python analysis.py      # genera output_summary.csv + 2 gráficos .png
```

## Estructura

```
data-cleaning-analysis/
├── data/
│   └── raw_survey_data.csv     # datos crudos de ejemplo (con inconsistencias intencionales)
├── clean_data.py                # limpieza y normalización
├── analysis.py                  # métricas + visualizaciones
└── requirements.txt
```

## Decisiones de diseño

- **No especifica" en vez de descartar filas**: en una encuesta real, un
  campo vacío suele ser información (alguien no quiso responder), no un
  error a eliminar. Descartar la fila entera perdería las demás respuestas
  válidas de esa persona.
- **Corregir y reportar, no fallar silenciosamente**: cada valor fuera de
  rango se cuenta y se informa al final de la corrida, para que la limpieza
  sea auditable en vez de una caja negra.
- **Definir las métricas a partir de la pregunta de negocio**: las medidas
  resumen (estrés promedio, productividad promedio por herramienta) se
  definieron a partir de la pregunta de investigación original ("¿el uso de
  IA se relaciona con estrés/productividad percibida?"), no a partir de qué
  columnas había disponibles en el dataset.
