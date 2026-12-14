# Checklist de entrega según la rúbrica

| Criterio | Evidencia incluida | Comprobación final antes de subir |
|---|---|---|
| Problema y persona usuaria | Problema acotado y persona usuaria descritos en la ficha | Explicar en 1 minuto quién la usaría y para qué |
| Datos y limpieza con Pandas | Properati, fuente declarada, conversión de tipos, imputación, IQR + Z-score y variable derivada | Confirmar que carga el ZIP real y revisar auditoría |
| Funcionamiento | app.py, carga local/descarga, manejo de errores y caché | Ejecutar de principio a fin sin errores |
| Interactividad | Tipo, zona, presupuesto, superficie, dormitorios y localidad | Cambiar cada control y comprobar actualización |
| Visualización | Dispersión, boxplot, barras y tabla con etiquetas | Revisar títulos, ejes, columnas y legibilidad |
| Uso de IA generativa | Vibe coding explicado en la ficha | Poder explicar qué se pidió a la IA y qué se corrigió |
| Prompts documentados | Tres prompts completos en la ficha y en PROMPTS_IA.md | Confirmar que se adjunta la ficha |
| Calidad del código | Módulos separados, funciones reutilizables y comentarios | Ejecutar python -m pytest -q y revisar estructura |
| Uso responsable | Sin API keys ni datos personales; nota sobre datos históricos y verificación | Confirmar que el repositorio no contiene secretos |
| Presentación | Guion de 5 minutos y preguntas probables | Grabar demo real de la app o presentarla en vivo |

## Criterio de honestidad técnica

No marcar como realizada una prueba visual o una publicación que todavía no se haya ejecutado. Para cerrar la entrega con evidencia completa, ejecutar la aplicación con el dataset Properati real, comprobar los controles y tomar tres capturas: pantalla inicial, filtros aplicados con gráficos y tabla, y pestaña de datos/metodología.
