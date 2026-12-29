# Quality & Defect Control

> **De la inspección al plan de acción: dónde y por qué falla la calidad en una planta**
> ⚠️ **Proyecto de portafolio demostrativo.** Todos los datos son **sintéticos** (generados con `data/generate_data.py`, semilla fija). No hay clientes, pacientes, casos ni empresas reales.

![Dashboard](dashboard/quality_dashboard.png)

## Problema de negocio
Una planta manufacturera inspecciona más de 1,6 millones de unidades al año, pero los reportes de rechazo no indican en qué tipo de defecto, línea o turno concentrar el esfuerzo. El objetivo es priorizar acciones de mejora con datos.

## Datos y origen
1,69 M de unidades inspeccionadas en 2025 (`data/inspecciones.csv`), por día, línea (4), turno (3) y tipo de defecto. La planta es **ficticia**. Un problema en la Línea C de noche y un lote defectuoso en la Línea B en junio son **supuestos declarados** en `generate_data.py`.

## Herramientas y metodología
Python (pandas, numpy, matplotlib), SQL (sqlite) para verificar y medidas DAX para Power BI. Diagrama de Pareto, tasa de defectos por línea y turno, y carta de control p semanal con límites a 3 sigma.

## Hallazgos
- Tasa de defectos de 2,66% (26.567 PPM) sobre 1,69 M de unidades.
- Soldadura (34%) y defectos dimensionales (30%) acumulan el 64% de los defectos.
- El turno de noche tiene 3,7% de defectos frente a 1,9% en el de mañana, y es el peor en las cuatro líneas.
- Línea C de noche: 5,3%, más de tres veces la mejor combinación (Línea D de mañana, 1,6%).
- La carta p marca 3 semanas consecutivas de junio sobre el límite superior (lote de materia prima en la Línea B) y 2 semanas por debajo del límite inferior.

## Recomendaciones
1. Plan de acción para soldadura y control dimensional (64% del problema).
2. Auditar el proceso de la Línea C en el turno de noche.
3. Revisar la trazabilidad del lote de materia prima de junio.

## Límites
- Datos sintéticos: los hallazgos reflejan los supuestos del generador y demuestran el método.
- La carta p asume subgrupos semanales independientes; no corrige autocorrelación.

## Estructura
```
data/        generador y dataset sintético
analysis/    analysis.py + tablas resultado
sql/         consultas de verificación
powerbi/     medidas DAX
dashboard/   build_dashboard.py + style.py + PNG
```

## Cómo reproducirlo
```bash
pip install -r requirements.txt
python data/generate_data.py
python analysis/analysis.py
python dashboard/build_dashboard.py
```
El análisis incluye una verificación cruzada (pandas contra SQL) y medidas DAX listas para Power BI en `powerbi/`.

*Autora: Valentina Castelar Saavedra · [LinkedIn](https://www.linkedin.com/in/valecastelarsaavedra/)*
