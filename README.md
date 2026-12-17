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


## Resultados (test: 2024-2025, excluyendo el 28-04-2025)
| Modelo | MAE (MWh) | MAPE |
|---|---|---|
| Baseline (mismo día de la semana anterior) | 29.970 | 4,34 % |
| LightGBM (calendario) | 22.399 | 3,24 % |
| LightGBM (calendario + temperatura) | 17.850 | 2,61 % |

## Decisiones y limitaciones
- El 28-04-2025 (apagón nacional) se excluye de la evaluación por ser un evento extraordinario.
- La temperatura usada es la observada, no la prevista, por lo que los resultados son algo optimistas.
- Los festivos son los de Andalucía, aunque la demanda es nacional.

Datos: Red Eléctrica (REData) y Open-Meteo.com.

## Experimentos
| Cambio | MAPE (test 2024-25) | Conclusión |
|---|---|---|
| + temperatura | 3,24 % → 2,61 % | Mejora clara, se mantiene |
| Festivos nacionales en vez de andaluces | 2,61 % → 2,61 % | Sin efecto apreciable |
| + grados frío/calor | 2,61 % → 2,64 % | Sin mejora: LightGBM ya aprende la forma de U |