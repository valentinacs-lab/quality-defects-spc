SELECT linea, turno, SUM(inspeccionadas) AS n, SUM(defectuosas) AS defectos, ROUND(1.0*SUM(defectuosas)/SUM(inspeccionadas),4) AS tasa FROM i GROUP BY linea, turno ORDER BY tasa DESC;
