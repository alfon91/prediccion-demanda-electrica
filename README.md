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


## Backtesting (ventana expansiva, MAPE %)
| Año | Baseline | Calendario | + Temperatura |
|---|---|---|---|
| 2019 | 4,06 | 2,70 | 1,96 |
| 2020 | 4,07 | 6,42 | 6,22 |
| 2021 | 4,08 | 3,09 | 2,54 |
| 2022 | 4,72 | 4,22 | 3,67 |
| 2023 | 4,78 | 3,74 | 3,12 |
| 2024 | 4,06 | 3,20 | 2,54 |
| 2025 | 4,62 | 3,36 | 2,66 |
| **Media sin 2020** | 4,39 | 3,39 | **2,75** |

## Conclusiones
- La temperatura mejora el modelo en todos los años probados.
- Festivos nacionales y grados frío/calor no aportan (probados, descartados).
- En 2020 el baseline supera a los modelos: no están preparados para eventos sin precedentes.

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

## Intervalos de predicción (80 %)
| | Cobertura | Anchura media |
|---|---|---|
| Regresión por cuantiles | 67,0 % | 44.919 MWh |
| + calibración conformal | XX % | XX MWh |

Los intervalos sin calibrar eran demasiado estrechos (sobreconfianza): el modelo se
ajusta a los datos de entrenamiento y subestima su error futuro. La calibración con
un periodo independiente (2023) corrige este sesgo.