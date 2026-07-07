from sqlalchemy import create_engine, text

engine = create_engine("sqlite:///healthcheck.db")

def consultar(sql, titulo):
    print(f"\n{titulo}")
    with engine.connect() as conn:
        for fila in conn.execute(text(sql)):
            print("  ", tuple(fila))

consultar("""
    SELECT ROUND(AVG(CASE WHEN prediccion <> asistio THEN 1.0 ELSE 0.0 END), 3) AS tasa_acierto,
           COUNT(*) AS total
    FROM historial_predicciones
""", "Tasa de acierto global:")




consultar("""
    SELECT modelo_version,
           ROUND(AVG(CASE WHEN prediccion <> asistio THEN 1.0 ELSE 0.0 END), 3) AS tasa_acierto,
           COUNT(*) AS predicciones
    FROM historial_predicciones
    GROUP BY modelo_version
    ORDER BY modelo_version
""", "Tasa de acierto por versión:")




consultar("""
    SELECT sede,
           ROUND(AVG(CASE WHEN prediccion <> asistio THEN 1.0 ELSE 0.0 END), 3) AS tasa
    FROM historial_predicciones
    GROUP BY sede
    HAVING AVG(CASE WHEN prediccion <> asistio THEN 1.0 ELSE 0.0 END) >= 0.75
    ORDER BY tasa DESC
""", "Sedes confiables (tasa >= 0.75):")