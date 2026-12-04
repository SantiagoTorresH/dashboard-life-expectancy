# Dashboard Interactivo: Esperanza de Vida y Factores Asociados (OMS)



<a href="https://dashboard-life-expectancy.streamlit.app/" target="_blank">
  <img src="https://static.streamlit.io/badges/streamlit_badge_black_white.svg" alt="Streamlit App">
</a>

## Descripción del Proyecto
Este proyecto transforma el Análisis Exploratorio de Datos (EDA) desarrollado en la Tarea 3 sobre el conjunto de datos *Life Expectancy (WHO)* en un dashboard interactivo construido con **Streamlit**. Su propósito es comunicar de forma visual, dinámica y accesible los patrones observados en los datos históricos de esperanza de vida, escolaridad, mortalidad y desarrollo a audiencias no técnicas y tomadores de decisiones.

A diferencia de un informe técnico centrado exclusivamente en cálculos estadísticos, esta aplicación permite explorar subconjuntos de información mediante filtros interactivos, observar indicadores clave en tiempo real y comprender los hallazgos principales junto con sus implicaciones prácticas y limitaciones observacionales, sin caer en interpretaciones causales apresuradas.

## Enlace al Dashboard Publicado
* **Streamlit Community Cloud:** 
  <a href="https://dashboard-life-expectancy.streamlit.app/" target="_blank">
    https://dashboard-life-expectancy.streamlit.app/
  </a>

## Captura de Pantalla del Dashboard
![Captura del dashboard en funcionamiento](dashboard1.png)
![Captura 2](captura_dashboard2.png)

## Hallazgos Principales del EDA
* **Brecha entre grupos de desarrollo:** Se observa una diferencia marcada y persistente en la esperanza de vida promedio entre los países clasificados como desarrollados y aquellos en desarrollo a lo largo del periodo analizado.
* **Asociación con escolaridad y mortalidad adulta:** Los registros con mayores promedios de años de escolaridad tienden a ubicarse en niveles más altos de esperanza de vida, mientras que la mortalidad adulta muestra una relación inversa marcada.
* **Evolución temporal:** La esperanza de vida promedio exhibe una trayectoria ascendente a lo largo de los años en los distintos grupos, aunque persisten brechas entre contextos.
* **Alcance interpretativo:** Al tratarse de datos observacionales, los patrones identificados reflejan asociaciones estadísticas útiles para priorizar análisis y políticas, no demostraciones de causalidad directa.

## Instalación y Ejecución Local
Sigue estos pasos para ejecutar la aplicación en tu equipo:

1. Clona o descarga este repositorio en tu computadora:
   ```bash
   git clone https://github.com/SantiagoTorresH/dashboard-life-expectancy.git 
   cd dashboard-life-expectancy

   - instala las dependencias necesarias con: 
   pip install -r requirements.txt
   - Ejecuta la aplicacion local en Streamlit:
   streamlit run app.py
   - Abre en tu navegador la dirección local indicada en la consola (habitualmente http://localhost:8501). 



Estudiante: [Santiago Torres Herrera]

Grupo: [Grupo15]

Curso: PROGRAMACION PARA EL ANALISIS DE DATOS / Tarea 4

Universidad: Universidad Nacional Abierta y a Distancia (UNAD)

Fecha: Diciembre de 2026