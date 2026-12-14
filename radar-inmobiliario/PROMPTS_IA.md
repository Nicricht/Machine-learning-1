# Prompts utilizados durante el vibe coding

Los siguientes prompts se documentan literalmente para transparentar cómo se guio a la IA generativa durante el desarrollo. La IA propuso estructuras y código; la selección de variables, las reglas de limpieza, las decisiones de visualización y la revisión final quedaron bajo control humano.

## Prompt 1. Preparación de datos

> Actúa como científico de datos senior en Python. Objetivo: preparar el dataset Properati para una aplicación de exploración inmobiliaria. Contexto: el CSV original tiene 146.660 filas y 19 columnas; las variables relevantes son lat, lon, l2, l3, rooms, bedrooms, bathrooms, surface_total, surface_covered, price y property_type. Restricciones: usa Pandas, conserva las unidades originales, imputa baños y superficies por tipo de propiedad, coordenadas por localidad, detecta extremos con IQR y Z-score y elimina solo los señalados por ambos métodos; no inventes datos ni resultados. Formato: entrega una función reutilizable, un resumen de calidad y comentarios claros.

## Prompt 2. Construcción de la aplicación

> Actúa como desarrollador senior especializado en Streamlit. Objetivo: construir Radar Inmobiliario con los datos Properati ya preparados. Contexto: la persona usuaria debe explorar publicaciones por tipo, zona, presupuesto, superficie, dormitorios y localidad. Restricciones: cada control debe actualizar indicadores, gráficos y tabla; usa Pandas y Plotly; conserva USD y m²; agrega manejo de errores, caché y descarga CSV; no uses API keys ni afirmes que los avisos siguen vigentes. Formato: entrega app.py completo, interfaz en español y código organizado.

## Prompt 3. Revisión y pruebas

> Actúa como QA senior de aplicaciones de datos. Objetivo: revisar Radar Inmobiliario antes de entregarlo. Contexto: la aplicación filtra Properati, calcula precio por m² y presenta gráficos y tablas dinámicas. Restricciones: no cambies la lógica del negocio sin justificarlo; comprueba columnas faltantes, nulos, filtros vacíos, presupuesto, superficies, dormitorios, localidades y resultados sin coincidencias; no inventes pruebas ejecutadas. Formato: entrega una lista de riesgos, pruebas automatizadas con pytest y correcciones concretas.

## Correcciones y decisiones manuales

- Se contrastaron las columnas con el notebook Properati usado en EV1/EV2.
- Se conservó el precio original en USD y la superficie en m²; no se escalaron porque son unidades que la persona usuaria necesita interpretar.
- Se mantuvo el criterio conservador de eliminar únicamente extremos detectados simultáneamente por IQR y Z-score.
- Se agregó el cálculo de precio por m² como variable derivada, sin reemplazar el precio original.
- Se incorporó caché para evitar repetir la lectura y limpieza del archivo en cada interacción.
- Se añadieron validaciones para columnas faltantes, datos vacíos, valores no válidos y filtros sin coincidencias.
- Se incorporó una nota que aclara que los datos son históricos y no representan disponibilidad actual ni tasaciones.
