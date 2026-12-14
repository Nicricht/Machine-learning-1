# Checklist de entrega según la rúbrica

| Criterio | Evidencia incluida | Comprobación final antes de subir |
|---|---|---|
| Problema y persona usuaria | Problema acotado y persona usuaria descritos en la ficha | Explicar en 1 minuto quién la usaría y para qué |
| Datos y limpieza con Pandas | Properati, fuente declarada, conversión de tipos, imputación, IQR + Z-score y variable derivada | Verificado en CI: 146.660 cargadas, 4.726 extremos excluidos, 141.934 finales y cero nulos |
| Funcionamiento | app.py, carga local/descarga, manejo de errores y caché | Verificado: smoke test de Streamlit y ejecución real en GitHub Actions |
| Interactividad | Tipo, zona, presupuesto, superficie, dormitorios y localidad | Cambiar cada control y comprobar actualización |
| Visualización | Dispersión, boxplot, barras y tabla con etiquetas | Revisar títulos, ejes, columnas y legibilidad |
| Uso de IA generativa | Vibe coding explicado en la ficha | Poder explicar qué se pidió a la IA y qué se corrigió |
| Prompts documentados | Tres prompts completos en la ficha y en PROMPTS_IA.md | Confirmar que se adjunta la ficha |
| Calidad del código | Módulos separados, funciones reutilizables y comentarios | Ejecutar python -m pytest -q y revisar estructura |
| Uso responsable | Sin API keys ni datos personales; nota sobre datos históricos y verificación | Confirmar que el repositorio no contiene secretos |
| Presentación | Guion de 5 minutos y preguntas probables | Tres capturas reales generadas; grabar video de 3–5 minutos o presentar en vivo |

## Criterio de honestidad técnica

La aplicación se ejecutó en un entorno limpio de GitHub Actions con el dataset Properati real. Se generaron tres capturas: exploración, comparación del mercado y datos/metodología. La publicación en Streamlit Community Cloud todavía es opcional: si no se publica, estas tres capturas sirven como evidencia de funcionamiento según el enunciado.
