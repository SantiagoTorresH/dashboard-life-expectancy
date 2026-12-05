import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from scipy import stats

st.set_page_config(
    page_title="Esperanza de Vida (OMS) — Dashboard Interactivo",
    layout="wide"
)

st.title("Esperanza de Vida y Factores Asociados (OMS)")
st.caption(
    "Extensión interactiva del Análisis Exploratorio de Datos (2,938 registros, 22 variables) "
    "orientada a la toma de decisiones"
)


@st.cache_data
def cargar_datos(ruta_csv: str) -> pd.DataFrame:
    df_local = pd.read_csv(ruta_csv)
    df_local.columns = df_local.columns.str.strip()
    if "Life expectancy" in df_local.columns:
        q25 = df_local["Life expectancy"].quantile(0.25)
        q75 = df_local["Life expectancy"].quantile(0.75)
        min_v = df_local["Life expectancy"].min()
        max_v = df_local["Life expectancy"].max()
        df_local["Life_Expectancy_Category"] = pd.cut(
            df_local["Life expectancy"],
            bins=[min_v, q25, q75, max_v],
            labels=["Baja", "Media", "Alta"],
            include_lowest=True
        )
    return df_local


df = cargar_datos("Life Expectancy Data.csv")

# --- SIDEBAR: FILTROS INTERACTIVOS ---
with st.sidebar:
    st.header("Filtros interactivos")

    estatus_opciones = sorted(df["Status"].dropna().unique().tolist())
    estatus_sel = st.multiselect(
        "Estatus de desarrollo del país",
        options=estatus_opciones,
        default=estatus_opciones
    )

    min_esc = float(df["Schooling"].min())
    max_esc = float(df["Schooling"].max())
    rango_esc = st.slider(
        "Años promedio de escolaridad (Schooling)",
        min_value=round(min_esc, 1),
        max_value=round(max_esc, 1),
        value=(round(min_esc, 1), round(max_esc, 1)),
        step=0.5
    )

    min_anio = int(df["Year"].min())
    max_anio = int(df["Year"].max())
    rango_anio = st.slider(
        "Periodo analizado (Año)",
        min_value=min_anio,
        max_value=max_anio,
        value=(min_anio, max_anio),
        step=1
    )

    buscar_pais = st.text_input("Buscar país (opcional)", placeholder="Ej. Colombia, Spain...")
    
    
    st.divider()
    st.markdown("**Autor:** Santiago Torres Herrera")
    st.caption("Curso: Programación para el análisis de datos (UNAD) · Grupo 15")

# Aplicar filtros de forma segura
df_filtrado = df[
    (df["Status"].isin(estatus_sel)) &
    (df["Schooling"].fillna(rango_esc[0]).between(rango_esc[0], rango_esc[1])) &
    (df["Year"].between(rango_anio[0], rango_anio[1]))
]

if buscar_pais.strip():
    df_filtrado = df_filtrado[
        df_filtrado["Country"].str.contains(buscar_pais.strip(), case=False, na=False)
    ]

if df_filtrado.empty:
    st.warning("No hay registros que coincidan con los filtros seleccionados. Ajusta los criterios en el panel lateral.")
    st.stop()

# --- SECCIÓN 1: EXPLORACIÓN DE DATOS ---
st.header("1. Exploración de datos🔍🔎")
c1, c2, c3, c4 = st.columns(4)
c1.metric("Registros filtrados", f"{len(df_filtrado):,}")
c2.metric("Países representados", f"{df_filtrado['Country'].nunique()}")
c3.metric(
    "Media Esperanza de Vida (años)",
    f"{df_filtrado['Life expectancy'].mean():.2f}" if not df_filtrado["Life expectancy"].dropna().empty else "N/A"
)
c4.metric(
    "Desviación Estándar (años)",
    f"{df_filtrado['Life expectancy'].std():.2f}" if not df_filtrado["Life expectancy"].dropna().empty else "N/A"
)

st.dataframe(df_filtrado, use_container_width=True, height=280)

# --- SECCIÓN 2: VISUALIZACIONES INTERACTIVAS ---
st.header("2. Visualizaciones interactivas👁️")
sns.set_theme(style="whitegrid")

col_g1, col_g2 = st.columns(2)

with col_g1:
    st.subheader("Distribución de Esperanza de Vida")
    fig1, ax1 = plt.subplots(figsize=(6, 4))
    sns.histplot(df_filtrado["Life expectancy"].dropna(), kde=True, bins=25, color="#4C72B0", ax=ax1)
    ax1.set_title("Distribución de la Esperanza de Vida en la Selección")
    ax1.set_xlabel("Esperanza de vida (años)")
    ax1.set_ylabel("Cantidad de registros")
    plt.tight_layout()
    st.pyplot(fig1)

with col_g2:
    st.subheader("Escolaridad vs. Esperanza de Vida")
    fig2, ax2 = plt.subplots(figsize=(6, 4))
    sns.scatterplot(
        data=df_filtrado,
        x="Schooling",
        y="Life expectancy",
        hue="Status",
        alpha=0.7,
        ax=ax2
    )
    ax2.set_title("Relación entre Años de Escolaridad y Esperanza de Vida")
    ax2.set_xlabel("Años promedio de escolaridad")
    ax2.set_ylabel("Esperanza de vida (años)")
    plt.tight_layout()
    st.pyplot(fig2)

col_g3, col_g4 = st.columns(2)

with col_g3:
    st.subheader("Mortalidad adulta por nivel de esperanza de vida")
    fig3, ax3 = plt.subplots(figsize=(6, 4))
    df_viol = df_filtrado.dropna(subset=["Life_Expectancy_Category", "Adult Mortality"])
    if not df_viol.empty:
        sns.violinplot(
            data=df_viol,
            x="Life_Expectancy_Category",
            y="Adult Mortality",
            order=["Baja", "Media", "Alta"],
            inner="quartile",
            palette="Set2",
            ax=ax3
        )
        ax3.set_title("Mortalidad Adulta según Nivel de Esperanza de Vida")
        ax3.set_xlabel("Nivel de esperanza de vida")
        ax3.set_ylabel("Mortalidad adulta (por 1,000 hab.)")
    else:
        ax3.text(0.5, 0.5, "Sin datos suficientes para este filtro", ha="center", va="center")
    plt.tight_layout()
    st.pyplot(fig3)

with col_g4:
    st.subheader("Evolución anual de la esperanza de vida")
    fig4, ax4 = plt.subplots(figsize=(6, 4))
    tendencia = df_filtrado.groupby(["Year", "Status"], as_index=False)["Life expectancy"].mean()
    if not tendencia.empty:
        sns.lineplot(data=tendencia, x="Year", y="Life expectancy", hue="Status", marker="o", ax=ax4)
        ax4.set_title("Tendencia Anual Promedio por Estatus")
        ax4.set_xlabel("Año")
        ax4.set_ylabel("Esperanza de vida promedio (años)")
    else:
        ax4.text(0.5, 0.5, "Sin datos suficientes para este filtro", ha="center", va="center")
    plt.tight_layout()
    st.pyplot(fig4)

# --- SECCIÓN 3: VALIDACIÓN ESTADÍSTICA ---
st.header("3. Validación estadística💹📊")
g_dev = df[df["Status"] == "Developed"]["Life expectancy"].dropna()
g_dep = df[df["Status"] == "Developing"]["Life expectancy"].dropna()
t_stat, p_val = stats.ttest_ind(g_dev, g_dep, equal_var=False)

st.info(
    f"**Prueba t de Welch (comparación entre grupos del conjunto completo):** "
    f"estadístico *t* = `{t_stat:.2f}`, *p-value* = `{p_val:.2e}`.\n\n"
    f"**Lectura en lenguaje claro:** El promedio de esperanza de vida en los países catalogados como "
    f"desarrollados (**{g_dev.mean():.1f} años**) es notoriamente superior al de los países en desarrollo "
    f"(**{g_dep.mean():.1f} años**). La evidencia estadística muestra que esta brecha no es producto "
    f"del azar en los datos, aunque observar una diferencia entre grupos no significa por sí solo que el "
    f"estatus económico sea la única causa de la variación."
)

# --- SECCIÓN 4: NARRATIVA PARA AUDIENCIA NO TÉCNICA ---
st.header("4. Hallazgos y recomendaciones - Narrativa analítica para audiencia no técnica 🔎")

st.markdown(
    """
    **¿Qué analicé?**  
    Revisé la información histórica reunida por la Organización Mundial de la Salud sobre esperanza de vida,
    educación, actividad económica y mortalidad en distintos países a lo largo del tiempo.

    **¿Qué encontré?**  
    Los países con mayores promedios de años de estudio y menores niveles de mortalidad en adultos tienden a
    presentar una mayor esperanza de vida. Asimismo, se observa una diferencia sostenida de alrededor de una
    década entre los grupos de países según su nivel de desarrollo, aunque todos los grupos muestran avances
    progresivos con el paso de los años.

    **¿Qué significa?**  
    Que el bienestar y la longevidad de una población están estrechamente ligados a condiciones de desarrollo
    social, educativo y de salud preventiva. Mirar solo un indicador aislado puede dejar por fuera factores
    clave que acompañan el progreso de un país o región.

    **¿Qué se recomendaría?**  
    Para quienes toman decisiones en políticas públicas o programas sociales, conviene priorizar acciones
    conjuntas que fortalezcan la permanencia escolar, amplíen la prevención en salud y concentren la
    atención en las poblaciones con mayores rezagos, verificando siempre en terreno las causas locales antes
    de intervenir.
    """
)

col_n1, col_n2 = st.columns(2)
with col_n1:
    fig_n1, ax_n1 = plt.subplots(figsize=(6, 3.8))
    prom_status = df_filtrado.groupby("Status", as_index=False)["Life expectancy"].mean()
    sns.barplot(data=prom_status, x="Status", y="Life expectancy", palette="pastel", ax=ax_n1)
    ax_n1.set_title("Promedio de Esperanza de Vida por Grupo")
    ax_n1.set_xlabel("Grupo de países")
    ax_n1.set_ylabel("Años promedio")
    plt.tight_layout()
    st.pyplot(fig_n1)

with col_n2:
    fig_n2, ax_n2 = plt.subplots(figsize=(6, 3.8))
    sns.regplot(
        data=df_filtrado.dropna(subset=["Schooling", "Life expectancy"]),
        x="Schooling",
        y="Life expectancy",
        scatter_kws={"alpha": 0.4},
        line_kws={"color": "crimson"},
        ax=ax_n2
    )
    ax_n2.set_title("Años de Estudio frente a Esperanza de Vida")
    ax_n2.set_xlabel("Años promedio de estudio")
    ax_n2.set_ylabel("Esperanza de vida (años)")
    plt.tight_layout()
    st.pyplot(fig_n2)
 
# print("Created by Santiago :) ")    
## Developed with the help of gemini. 