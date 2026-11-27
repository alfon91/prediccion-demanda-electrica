# Predicción de la demanda eléctrica en España

Proyecto de predicción de series temporales con datos abiertos de Red Eléctrica (REData).

## Objetivo
Predecir la demanda eléctrica diaria y comparar distintos modelos
(baseline, SARIMA, LightGBM) con validación temporal.

## Estado del proyecto
- [x] Descarga de datos desde la API de REData
- [ ] Exploración y análisis de la serie
- [ ] Modelos y backtesting
- [ ] App de predicción desplegada

## Cómo ejecutarlo
1. Crea y activa un entorno virtual: `python -m venv .venv`
2. Instala las dependencias: `pip install requests pandas`
3. Ejecuta: `python src/descargar_datos.py`