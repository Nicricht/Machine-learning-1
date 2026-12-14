# Radar Inmobiliario

Aplicación web académica desarrollada con **Python, Streamlit, Pandas y Plotly** para explorar publicaciones históricas del dataset Properati.

## Objetivo

Ayudar a una persona que está explorando el mercado inmobiliario a comparar publicaciones por tipo de propiedad, zona, presupuesto, superficie y dormitorios. La aplicación calcula indicadores descriptivos y permite descargar los resultados filtrados.

> Los datos son históricos. La aplicación no confirma disponibilidad actual, no predice el precio de una propiedad y no reemplaza una tasación profesional.

## Funcionalidades

- Filtros interactivos por tipo de propiedad, zona, presupuesto máximo, superficie mínima, dormitorios y localidad.
- Indicadores dinámicos: publicaciones encontradas, precio mediano, precio mediano por m² y superficie mediana.
- Gráfico de dispersión de superficie frente a precio.
- Comparación de precios por tipo de propiedad y por zona.
- Tabla de resultados y descarga CSV.
- Auditoría visible del proceso de limpieza.

## Datos y procedencia

Se utiliza `DS1-18-Datos-Properati.csv`, el mismo dataset académico de propiedades argentinas trabajado en el repositorio [Nicricht/Machine-learning-1](https://github.com/Nicricht/Machine-learning-1/tree/evaluacion-transversal). El archivo original está dentro de `Evaluación Parcial 1 - Dataset.zip`.

La aplicación busca el ZIP en la raíz del repositorio o en `data/`. Si no lo encuentra, intenta descargarlo desde la rama pública del repositorio. También reconoce el CSV original o el CSV preparado de EV1 si se colocan junto al proyecto.

## Preparación de datos con Pandas

1. Selección de las 11 columnas necesarias para la exploración.
2. Conversión de columnas numéricas y categóricas a tipos consistentes.
3. Imputación de `bathrooms`, `surface_total` y `surface_covered` mediante medianas por tipo de propiedad.
4. Imputación de `lat` y `lon` mediante medianas por localidad.
5. Detección de valores extremos mediante IQR y Z-score. Para excluir un registro se exige que ambos métodos lo identifiquen, siguiendo el criterio aplicado en EV1.
6. Eliminación de valores faltantes o infinitos en las columnas del análisis y de precios/superficies no positivos.
7. Creación de `price_per_m2`, calculada como `price / surface_total`, sin alterar el precio original.

No se escalan los precios ni las superficies: la aplicación necesita conservar sus unidades originales para que los indicadores se interpreten en USD y m².

## Instalación rápida en Windows

Abre PowerShell dentro de la carpeta `radar-inmobiliario` y ejecuta:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
streamlit run app.py
```

La aplicación se abrirá en el navegador, normalmente en `http://localhost:8501`.

Si PowerShell bloquea la activación del entorno, utiliza esta alternativa sin activar el entorno:

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m streamlit run app.py
```

## Instalación en Linux / macOS

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
streamlit run app.py
```

## Pruebas automáticas

```bash
python -m pip install -r requirements-dev.txt
python -m pytest -q
```

Las pruebas unitarias usan datos pequeños de ejemplo; el smoke test ejecuta la aplicación. GitHub Actions también valida el ZIP real: 146.660 filas cargadas, 4.726 extremos excluidos, 141.934 filas finales y cero nulos. El workflow genera tres capturas reales de la aplicación en `artifacts/`.

## Publicación en Streamlit Community Cloud

1. Sube esta carpeta a un repositorio GitHub.
2. En Streamlit Community Cloud selecciona **New app**.
3. Selecciona el repositorio, la rama y el archivo `app.py`.
4. Si la carpeta está dentro de un repositorio, configura el archivo principal como `radar-inmobiliario/app.py`.
5. Configura `radar-inmobiliario/requirements.txt` como archivo de dependencias si la plataforma lo solicita.
6. Publica y prueba los filtros, los gráficos, la tabla y la descarga.

No se necesita API key: la IA generativa se utilizó durante el proceso de desarrollo mediante vibe coding y sus prompts están documentados en `FICHA_PROYECTO.md` y `PROMPTS_IA.md`.

## Estructura

```text
radar-inmobiliario/
├── app.py
├── data_loader.py
├── data_processing.py
├── requirements.txt
├── requirements-dev.txt
├── README.md
├── FICHA_PROYECTO.md
├── PROMPTS_IA.md
├── GUION_PRESENTACION.md
├── CHECKLIST_RUBRICA.md
├── .streamlit/
│   └── config.toml
└── tests/
    └── test_processing.py
```
