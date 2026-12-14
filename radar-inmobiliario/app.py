from __future__ import annotations

from pathlib import Path

import pandas as pd
import plotly.express as px
import streamlit as st

from data_loader import load_properati
from data_processing import filter_properties

st.set_page_config(
    page_title="Radar Inmobiliario | Properati",
    page_icon="🏠",
    layout="wide",
    initial_sidebar_state="expanded",
)

st.markdown(
    """
    <style>
      :root { --radar-red: #B30000; --radar-gold: #D6A400; --radar-ink: #171717; }
      .block-container { padding-top: 1.6rem; padding-bottom: 2rem; }
      .radar-eyebrow { color: var(--radar-red); font-weight: 800; letter-spacing: .12em;
                       text-transform: uppercase; font-size: .75rem; }
      .radar-title { color: var(--radar-ink); font-size: 2.35rem; font-weight: 850;
                     line-height: 1.08; margin: .15rem 0 .45rem 0; }
      .radar-subtitle { color: #454545; font-size: 1rem; margin-bottom: 1.1rem; }
      .radar-note { border-left: 4px solid var(--radar-gold); padding: .65rem .9rem;
                    background: #FFF9E6; border-radius: 0 .5rem .5rem 0; color: #292929; }
      [data-testid="stMetric"] { background: #FFFDF7; border: 1px solid #E8DDB8;
                                  padding: .85rem 1rem; border-radius: .7rem; }
      [data-testid="stMetricLabel"] { color: #454545; }
      h2, h3 { color: #171717; }
      footer { visibility: hidden; }
    </style>
    """,
    unsafe_allow_html=True,
)


@st.cache_data(show_spinner="Cargando y preparando las publicaciones de Properati...")
def get_dataset():
    return load_properati(Path(__file__).resolve().parent)


def reset_filters():
    for key in [
        "filter_types", "filter_zones", "filter_budget",
        "filter_surface", "filter_bedrooms", "filter_locality",
    ]:
        st.session_state.pop(key, None)


st.markdown('<div class="radar-eyebrow">Explorador de mercado · Properati</div>', unsafe_allow_html=True)
st.markdown('<div class="radar-title">Radar Inmobiliario</div>', unsafe_allow_html=True)
st.markdown(
    '<div class="radar-subtitle">Explora propiedades en venta, compara precios y descubre '
    'cómo cambian los valores según el tipo de inmueble, la superficie y la zona.</div>',
    unsafe_allow_html=True,
)
st.markdown(
    '<div class="radar-note"><b>Nota:</b> este proyecto analiza publicaciones históricas del '
    'dataset Properati. Los resultados son descriptivos y no representan disponibilidad actual '
    'ni una tasación oficial.</div>',
    unsafe_allow_html=True,
)

try:
    df, quality_report, source_name = get_dataset()
except Exception as error:  # noqa: BLE001
    st.error("No fue posible cargar el dataset Properati.")
    st.exception(error)
    st.info(
        "Solución: coloca 'Evaluación Parcial 1 - Dataset.zip' en la raíz del repositorio "
        "o dentro de la carpeta data y vuelve a ejecutar la aplicación."
    )
    st.stop()

if df.empty:
    st.error("El proceso de limpieza no dejó publicaciones disponibles para explorar.")
    st.stop()

# Controles de exploración: todos se aplican al conjunto que alimenta métricas, gráficos y tabla.
with st.sidebar:
    st.markdown("## Filtros de búsqueda")
    st.caption("Cada control actualiza los indicadores, gráficos y resultados.")

    type_options = sorted(df["property_type"].dropna().unique().tolist())
    selected_types = st.multiselect(
        "Tipo de propiedad",
        options=type_options,
        default=type_options,
        help="Selecciona uno o varios tipos de inmueble.",
        key="filter_types",
    )

    zone_options = sorted(df["l2"].dropna().unique().tolist())
    selected_zones = st.multiselect(
        "Zona",
        options=zone_options,
        default=zone_options,
        help="Filtra por zona geográfica principal (l2).",
        key="filter_zones",
    )

    min_price = max(0, int(df["price"].min()))
    max_price_data = max(min_price + 1, int(df["price"].max()))
    default_budget = max_price_data
    max_budget = st.slider(
        "Presupuesto máximo (USD)",
        min_value=min_price,
        max_value=max_price_data,
        value=default_budget,
        step=max(1, int((max_price_data - min_price) / 200) or 1),
        format="$%d",
        key="filter_budget",
    )

    surface_max = max(1, int(df["surface_total"].quantile(0.99)))
    min_surface = st.slider(
        "Superficie mínima (m²)",
        min_value=0,
        max_value=surface_max,
        value=0,
        step=max(1, int(surface_max / 100)),
        key="filter_surface",
    )

    bedroom_options = [0, 1, 2, 3, 4, 5]
    min_bedrooms = st.selectbox(
        "Dormitorios mínimos",
        options=bedroom_options,
        index=0,
        format_func=lambda value: "Cualquiera" if value == 0 else ("5 o más" if value == 5 else str(value)),
        key="filter_bedrooms",
    )

    locality_query = st.text_input(
        "Buscar localidad",
        placeholder="Ej.: Palermo, Belgrano, Morón...",
        key="filter_locality",
    )

    st.divider()
    st.caption("Los filtros pueden combinarse. Usa 'Limpiar filtros' para reiniciar la búsqueda.")
    st.button("Limpiar filtros", use_container_width=True, on_click=reset_filters)

filtered = filter_properties(
    df,
    property_types=selected_types,
    zones=selected_zones,
    max_price=max_budget,
    min_surface=min_surface,
    min_bedrooms=min_bedrooms,
    locality_query=locality_query,
)

st.markdown("### Resumen de tu búsqueda")
if filtered.empty:
    st.warning("No encontramos propiedades con esta combinación de filtros. Amplía el presupuesto o reduce los requisitos.")
else:
    median_price = filtered["price"].median()
    median_m2 = filtered["price_per_m2"].median()
    median_surface = filtered["surface_total"].median()

    kpi1, kpi2, kpi3, kpi4 = st.columns(4)
    kpi1.metric("Publicaciones encontradas", f"{len(filtered):,}".replace(",", "."))
    kpi2.metric("Precio mediano", f"USD {median_price:,.0f}".replace(",", "."))
    kpi3.metric("Precio mediano por m²", f"USD {median_m2:,.0f}".replace(",", "."))
    kpi4.metric("Superficie mediana", f"{median_surface:,.0f} m²".replace(",", "."))

    tab_explore, tab_market, tab_method = st.tabs(
        ["Explorar propiedades", "Comparar el mercado", "Datos y metodología"]
    )

    with tab_explore:
        left, right = st.columns([1.2, 1])
        with left:
            st.markdown("#### Precio y superficie")
            chart_data = filtered
            if len(chart_data) > 2500:
                chart_data = chart_data.sample(2500, random_state=42)
            scatter = px.scatter(
                chart_data,
                x="surface_total",
                y="price",
                color="property_type",
                hover_data={
                    "l2": True,
                    "l3": True,
                    "rooms": True,
                    "bedrooms": True,
                    "bathrooms": True,
                    "price_per_m2": ":.0f",
                },
                labels={
                    "surface_total": "Superficie total (m²)",
                    "price": "Precio (USD)",
                    "property_type": "Tipo de propiedad",
                },
                title="Relación entre superficie y precio",
                opacity=0.62,
            )
            scatter.update_layout(legend_title_text="Tipo de propiedad", height=440)
            st.plotly_chart(scatter, use_container_width=True)
            if len(filtered) > len(chart_data):
                st.caption(f"Para agilizar el gráfico se muestran {len(chart_data):,} puntos de una selección de {len(filtered):,} publicaciones. La tabla conserva todos los resultados.".replace(",", "."))

        with right:
            st.markdown("#### Distribución de precios")
            box = px.box(
                filtered,
                x="property_type",
                y="price",
                color="property_type",
                labels={
                    "property_type": "Tipo de propiedad",
                    "price": "Precio (USD)",
                },
                title="Precios por tipo de propiedad",
                points=False,
            )
            box.update_layout(showlegend=False, height=440)
            st.plotly_chart(box, use_container_width=True)

        st.markdown("#### Publicaciones que coinciden con tu búsqueda")
        display_columns = [
            "property_type", "l2", "l3", "price", "surface_total",
            "price_per_m2", "rooms", "bedrooms", "bathrooms",
        ]
        table = filtered[display_columns].sort_values("price", ascending=True).head(100).rename(
            columns={
                "property_type": "Tipo",
                "l2": "Zona",
                "l3": "Localidad",
                "price": "Precio (USD)",
                "surface_total": "Superficie (m²)",
                "price_per_m2": "USD por m²",
                "rooms": "Ambientes",
                "bedrooms": "Dormitorios",
                "bathrooms": "Baños",
            }
        )
        st.dataframe(
            table,
            use_container_width=True,
            hide_index=True,
            column_config={
                "Precio (USD)": st.column_config.NumberColumn(format="$%.0f"),
                "Superficie (m²)": st.column_config.NumberColumn(format="%.0f m²"),
                "USD por m²": st.column_config.NumberColumn(format="$%.0f"),
            },
        )
        st.caption("Se muestran hasta 100 resultados ordenados por precio. Los indicadores y gráficos usan todas las publicaciones filtradas.")

        csv_bytes = filtered[display_columns].to_csv(index=False).encode("utf-8-sig")
        st.download_button(
            "Descargar resultados filtrados (CSV)",
            data=csv_bytes,
            file_name="radar_inmobiliario_resultados.csv",
            mime="text/csv",
        )

    with tab_market:
        st.markdown("#### Comparación por zona")
        by_zone = (
            filtered.groupby("l2", observed=False)
            .agg(
                publicaciones=("price", "size"),
                precio_mediano=("price", "median"),
                usd_m2_mediano=("price_per_m2", "median"),
            )
            .sort_values("usd_m2_mediano", ascending=False)
            .head(12)
            .reset_index()
        )
        zone_chart = px.bar(
            by_zone.sort_values("usd_m2_mediano"),
            x="usd_m2_mediano",
            y="l2",
            orientation="h",
            color="usd_m2_mediano",
            labels={
                "l2": "Zona",
                "usd_m2_mediano": "Precio mediano (USD/m²)",
            },
            title="Zonas con mayor precio mediano por metro cuadrado",
            hover_data={"publicaciones": True, "precio_mediano": ":,.0f"},
        )
        zone_chart.update_layout(height=480, coloraxis_showscale=False)
        st.plotly_chart(zone_chart, use_container_width=True)
        st.caption("Comparación descriptiva: las diferencias también pueden reflejar que las propiedades de cada zona tienen características distintas.")

        type_summary = (
            filtered.groupby("property_type", observed=False)
            .agg(
                publicaciones=("price", "size"),
                precio_mediano=("price", "median"),
                superficie_mediana=("surface_total", "median"),
                usd_m2_mediano=("price_per_m2", "median"),
            )
            .reset_index()
            .sort_values("publicaciones", ascending=False)
            .rename(
                columns={
                    "property_type": "Tipo de propiedad",
                    "publicaciones": "Publicaciones",
                    "precio_mediano": "Precio mediano (USD)",
                    "superficie_mediana": "Superficie mediana (m²)",
                    "usd_m2_mediano": "Precio mediano (USD/m²)",
                }
            )
        )
        st.markdown("#### Indicadores por tipo de propiedad")
        st.dataframe(type_summary, use_container_width=True, hide_index=True)

        if len(by_zone):
            lowest = by_zone.sort_values("usd_m2_mediano").iloc[0]
            highest = by_zone.sort_values("usd_m2_mediano", ascending=False).iloc[0]
            st.info(
                f"En esta selección, {lowest['l2']} presenta el menor precio mediano por m² "
                f"(USD {lowest['usd_m2_mediano']:,.0f}), mientras que {highest['l2']} presenta "
                f"el mayor (USD {highest['usd_m2_mediano']:,.0f}).".replace(",", ".")
            )

    with tab_method:
        st.markdown("#### Fuente de datos")
        st.write(
            "Dataset DS1-18-Datos-Properati.csv, utilizado previamente en el proyecto académico "
            "de viviendas argentinas. Contiene publicaciones históricas de propiedades en Argentina."
        )
        st.markdown(
            "[Consultar repositorio y dataset original](https://github.com/Nicricht/Machine-learning-1/tree/evaluacion-transversal)"
        )
        st.write(f"Archivo cargado: **{source_name}**")

        st.markdown("#### Transformaciones aplicadas con Pandas")
        st.markdown(
            "1. Conversión de variables numéricas y categóricas a tipos consistentes.\n"
            "2. Imputación de valores faltantes mediante medianas por tipo de propiedad y por localidad.\n"
            "3. Detección de valores extremos con IQR y Z-score; solo se excluyen registros identificados por ambos métodos.\n"
            "4. Eliminación de valores no válidos para precio o superficie y cálculo de price_per_m2 = price / surface_total."
        )

        st.markdown("#### Auditoría de calidad")
        q1, q2, q3, q4 = st.columns(4)
        q1.metric("Filas cargadas", f"{quality_report['rows_loaded']:,}".replace(",", "."))
        q2.metric("Extremos excluidos", f"{quality_report['outliers_removed']:,}".replace(",", "."))
        q3.metric("Filas finales", f"{quality_report['rows_final']:,}".replace(",", "."))
        q4.metric("Nulos finales", f"{quality_report['missing_values_final']:,}".replace(",", "."))
        st.caption(
            f"Filas con duplicados exactos detectadas en el origen: "
            f"{quality_report['duplicate_rows_detected']:,}. No se eliminan automáticamente "
            "para conservar el criterio de preparación de EV1.".replace(",", ".")
        )

        st.markdown("#### Qué se verificó")
        st.markdown(
            "- Que las columnas utilizadas existan en el archivo.\n"
            "- Que las variables numéricas se puedan convertir correctamente.\n"
            "- Que las imputaciones no dejen valores faltantes en las columnas del análisis.\n"
            "- Que el precio y la superficie sean positivos antes de calcular USD/m².\n"
            "- Que cada filtro se aplique a los indicadores, gráficos y tabla.\n"
            "- Que las visualizaciones tengan títulos y etiquetas comprensibles."
        )

st.divider()
st.caption(
    "Radar Inmobiliario · Proyecto final C&P 3 · Herramienta académica de exploración de datos. "
    "No sustituye una tasación profesional ni confirma que una publicación siga vigente."
)
