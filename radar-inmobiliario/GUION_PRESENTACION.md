# Guion de presentación: 5 minutos

## 0:00–1:00 | Problema y persona usuaria

“Radar Inmobiliario nace de un problema concreto: cuando una persona busca una propiedad, necesita comparar precios, superficies y ubicaciones. Revisar muchos avisos manualmente toma tiempo y hace difícil identificar alternativas dentro de un presupuesto. La aplicación está pensada para una persona que está explorando propiedades en Argentina y necesita una primera comparación basada en datos. Para construirla utilicé el dataset Properati que ya había trabajado en el curso.”

## 1:00–4:00 | Demostración de la aplicación

1. “Al abrir la aplicación vemos el resumen de publicaciones. En la ejecución con el dataset limpio aparecen 141.934 publicaciones, un precio mediano de USD 163.000, un precio mediano de USD 2.224 por metro cuadrado y una superficie mediana de 72 m². Estos indicadores cambian al modificar los filtros.”
2. “Primero selecciono uno o varios tipos de propiedad. Se actualizan los resultados y los gráficos.”
3. “Después cambio la zona. Así puedo comparar publicaciones de distintas áreas.”
4. “Ahora reduzco el presupuesto máximo y aumento la superficie mínima. La tabla muestra solo las publicaciones que cumplen esas condiciones.”
5. “También puedo indicar dormitorios mínimos y buscar una localidad escribiendo parte de su nombre.”
6. “El gráfico de dispersión permite observar cómo se relacionan la superficie y el precio. El gráfico de cajas compara la distribución de precios entre tipos de propiedad.”
7. “En la pestaña de comparación puedo revisar el precio mediano por metro cuadrado en cada zona. Finalmente, puedo descargar los resultados filtrados en CSV.”

## 4:00–5:00 | Aprendizajes y cierre

“Para preparar los datos utilicé Pandas: cargué 146.660 filas, excluí 4.726 registros extremos detectados con IQR y Z-score, y obtuve 141.934 filas sin valores faltantes. Corregí tipos, imputé valores faltantes mediante medianas agrupadas y calculé el precio por metro cuadrado. Utilicé IA generativa mediante vibe coding para proponer código y estructura, pero revisé las columnas, las reglas de limpieza, los filtros y las salidas. Aprendí que una buena aplicación de datos no consiste solo en mostrar gráficos: debe resolver una necesidad concreta, permitir explorar los datos y comunicar con claridad sus limitaciones. Radar Inmobiliario usa datos históricos, por lo que sirve para explorar patrones, no para confirmar avisos vigentes ni reemplazar una tasación.”

## Preguntas que podrían hacer

**¿Por qué utilizaste la mediana y no la media?** Porque los precios y las superficies pueden tener distribuciones asimétricas; la mediana es menos sensible a valores extremos y representa mejor el centro de la distribución.

**¿Qué es el precio por metro cuadrado?** Es el precio dividido por la superficie total. Permite comparar publicaciones de superficies diferentes, aunque no considera por sí solo ubicación, estado, antigüedad ni otras características.

**¿Qué hacen IQR y Z-score?** Son dos métodos para identificar valores alejados del comportamiento general. Se mantuvo el criterio conservador de excluir solo los registros identificados por ambos.

**¿La IA toma las decisiones de la aplicación?** No. Se utilizó durante el desarrollo para proponer código. Los filtros, cálculos y gráficos se ejecutan con reglas programadas en Python.

**¿Los avisos siguen disponibles?** No se puede asegurar. El dataset es histórico y la aplicación lo presenta como material de análisis.
