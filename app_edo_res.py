# app_edo_resultados.py

import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots

# --- Configuración inicial de la página ---
st.set_page_config(
    page_title="Estado de Resultados Operativo",
    layout="wide",
    page_icon="📊",
    initial_sidebar_state="expanded"
)

# CSS personalizado para mejor UX
st.markdown("""
<style>
    .metric-container {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 1rem;
        border-radius: 10px;
        box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
        margin: 0.5rem 0;
    }
    .metric-value {
        font-size: 2rem;
        font-weight: bold;
        color: white;
        margin: 0;
    }
    .metric-label {
        font-size: 0.9rem;
        color: rgba(255, 255, 255, 0.8);
        margin: 0;
    }
    .sidebar .sidebar-content {
        background: linear-gradient(180deg, #f8f9fa 0%, #e9ecef 100%);
    }
    .main-header {
        background: linear-gradient(90deg, #4CAF50, #45a049);
        padding: 2rem;
        border-radius: 15px;
        margin-bottom: 2rem;
        text-align: center;
    }
    .main-title {
        color: white;
        font-size: 2.5rem;
        margin: 0;
        text-shadow: 2px 2px 4px rgba(0,0,0,0.3);
    }
    .main-subtitle {
        color: rgba(255, 255, 255, 0.9);
        font-size: 1.2rem;
        margin: 0.5rem 0 0 0;
    }
</style>
""", unsafe_allow_html=True)

# Header principal mejorado
st.markdown("""
<div class="main-header">
    <h1 class="main-title">📊 Estado de Resultados Operativo</h1>
    <p class="main-subtitle">Análisis Financiero Multianual • Visualización de KPIs</p>
</div>
""", unsafe_allow_html=True)

# --- Carga de archivo desde la barra lateral ---
st.sidebar.markdown("### 📁 Configuración")
st.sidebar.markdown("---")

with st.sidebar:
    st.markdown("#### Cargar Archivo Excel")
    archivo = st.file_uploader(
        "Selecciona el archivo base (.xlsx)",
        type=["xlsx"],
        help="El archivo debe contener las hojas: 'Edo_Resultados', 'Metadatos' y 'Parametros'"
    )

if archivo is None:
    st.markdown("""
    <div style='text-align: center; padding: 3rem; background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); border-radius: 15px; color: white;'>
        <h2>🚀 ¡Comencemos!</h2>
        <p style='font-size: 1.2rem; margin: 1rem 0;'>Carga un archivo Excel con la hoja 'Edo_Resultados' para comenzar el análisis</p>
        <p style='opacity: 0.8;'>Formatos soportados: .xlsx</p>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("### 📋 Estructura requerida del archivo:")
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.markdown("""
        **📊 Hoja: Edo_Resultados**
        - Año
        - Categoria
        - Subcategoria
        - Monto
        """)
    
    with col2:
        st.markdown("""
        **📄 Hoja: Metadatos**
        - Información descriptiva
        - Fechas de actualización
        - Responsables
        """)
    
    with col3:
        st.markdown("""
        **⚙️ Hoja: Parametros**
        - Configuraciones
        - Umbrales
        - Variables de control
        """)
    
    st.stop()

# --- Lectura de hojas con mejor manejo de errores ---
with st.spinner("📂 Cargando y procesando datos..."):
    try:
        df = pd.read_excel(archivo, sheet_name="Edo_Resultados")
        metadatos = pd.read_excel(archivo, sheet_name="Metadatos")
        parametros = pd.read_excel(archivo, sheet_name="Parametros")
        
        # Mostrar información del archivo cargado
        st.sidebar.success("✅ Archivo cargado correctamente")
        st.sidebar.markdown(f"**📊 Registros:** {len(df):,}")
        st.sidebar.markdown(f"**📅 Años:** {df['Año'].nunique()}")
        st.sidebar.markdown(f"**🏷️ Categorías:** {df['Categoria'].nunique()}")
        
    except Exception as e:
        st.error(f"❌ Error al leer el archivo: {e}")
        st.markdown("""
        ### 🔧 Posibles soluciones:
        - Verifica que el archivo tenga las hojas requeridas
        - Asegúrate de que las columnas tengan los nombres correctos
        - Revisa que no haya celdas vacías en las columnas principales
        """)
        st.stop()

# --- Normalización básica ---
df["Año"] = df["Año"].astype(int)
df["Monto"] = df["Monto"].astype(float)

# --- Filtros principales mejorados ---
st.markdown("### 🎛️ Controles de Análisis")

col_f1, col_f2, col_f3 = st.columns([2, 2, 1])

with col_f1:
    años_disponibles = sorted(df["Año"].unique())
    año_sel = st.selectbox(
        "📅 Año base para análisis:",
        años_disponibles,
        index=len(años_disponibles) - 1,
        help="Selecciona el año principal para mostrar KPIs"
    )

with col_f2:
    vista = st.selectbox(
        "🔍 Nivel de detalle:",
        ["Global", "Por Categoría", "Por Subcategoría"],
        help="Elige el nivel de granularidad para el análisis"
    )

with col_f3:
    st.markdown("**🎯 Año Activo**")
    st.markdown(f"<div style='font-size: 2rem; color: #4CAF50; font-weight: bold; text-align: center;'>{año_sel}</div>", unsafe_allow_html=True)

# --- Agregados por año y categoría ---
pivot = (
    df.groupby(["Año", "Categoria"])["Monto"]
    .sum()
    .reset_index()
)

pivot_total = (
    pivot.groupby("Año")["Monto"]
    .sum()
    .reset_index()
    .rename(columns={"Monto": "Total"})
)

df_merge = pivot.merge(pivot_total, on="Año", how="left")
df_merge["Participacion_%"] = (
    df_merge["Monto"] / df_merge["Total"] * 100
)

# --- Función para calcular KPIs por año ---
def calc_kpis(df_base, año):
    ingresos = df_base.loc[
        (df_base["Año"] == año) & (df_base["Categoria"] == "Ingresos"),
        "Monto"
    ].sum()

    costos = df_base.loc[
        (df_base["Año"] == año) & (df_base["Categoria"] == "Costos"),
        "Monto"
    ].sum()

    gastos = df_base.loc[
        (df_base["Año"] == año) & (df_base["Categoria"].str.contains("Gasto")),
        "Monto"
    ].sum()

    impuestos = df_base.loc[
        (df_base["Año"] == año) & (df_base["Categoria"] == "Impuestos"),
        "Monto"
    ].sum()

    margen_bruto = (ingresos - costos) / ingresos * 100 if ingresos else np.nan
    margen_operativo = (ingresos - costos - gastos) / ingresos * 100 if ingresos else np.nan
    utilidad_neta = ingresos - costos - gastos - impuestos
    margen_neto = utilidad_neta / ingresos * 100 if ingresos else np.nan

    return ingresos, costos, gastos, impuestos, margen_bruto, margen_operativo, utilidad_neta, margen_neto

# --- Función para calcular CAGR ---
def calculate_cagr(df_cagr):
    """Calcula la Tasa de Crecimiento Anual Compuesta (CAGR) para los ingresos."""
    df_ingresos = df_cagr[df_cagr['Categoria'] == 'Ingresos'].groupby('Año')['Monto'].sum().reset_index()
    if len(df_ingresos) < 2:
        return np.nan
    
    df_ingresos = df_ingresos.sort_values('Año')
    
    start_year_data = df_ingresos.iloc[0]
    end_year_data = df_ingresos.iloc[-1]
    
    start_value = start_year_data['Monto']
    end_value = end_year_data['Monto']
    num_years = end_year_data['Año'] - start_year_data['Año']
    
    if start_value <= 0 or num_years <= 0:
        return np.nan
        
    cagr = ((end_value / start_value) ** (1 / num_years)) - 1
    return cagr * 100


ing, cos, gas, imp, m_bruto, m_oper, util_neta, m_neto = calc_kpis(df, año_sel)
cagr_ingresos = calculate_cagr(df)

# --- KPIs principales con mejor diseño ---
st.markdown("### � Indicadores Financieros Principales")

# Función para crear métricas con delta
def mostrar_kpi_anterior(df_base, año_actual, metrica_func):
    año_anterior = año_actual - 1
    if año_anterior in df_base["Año"].values:
        return metrica_func(df_base, año_anterior)
    return None

# Calcular KPIs del año anterior para comparación
kpis_anteriores = None
if año_sel - 1 in df["Año"].values:
    ing_ant, cos_ant, gas_ant, imp_ant, m_bruto_ant, m_oper_ant, util_neta_ant, m_neto_ant = calc_kpis(df, año_sel - 1)
    kpis_anteriores = {
        'ingresos': ing_ant, 'utilidad': util_neta_ant, 
        'm_bruto': m_bruto_ant, 'm_oper': m_oper_ant,
        'gastos': gas_ant, 'm_neto': m_neto_ant
    }

k1, k2, k3, k4 = st.columns(4)

with k1:
    delta_ing = ing - kpis_anteriores['ingresos'] if kpis_anteriores else None
    st.metric(
        "💵 Ingresos", 
        f"${ing:,.0f}",
        delta=f"${delta_ing:,.0f}" if delta_ing else None
    )

with k2:
    delta_util = util_neta - kpis_anteriores['utilidad'] if kpis_anteriores else None
    st.metric(
        "🎯 Utilidad Neta", 
        f"${util_neta:,.0f}",
        delta=f"${delta_util:,.0f}" if delta_util else None
    )

with k3:
    delta_mb = m_bruto - kpis_anteriores['m_bruto'] if kpis_anteriores else None
    st.metric(
        "📈 Margen Bruto", 
        f"{m_bruto:.1f}%",
        delta=f"{delta_mb:.1f}%" if delta_mb else None
    )

with k4:
    delta_mo = m_oper - kpis_anteriores['m_oper'] if kpis_anteriores else None
    st.metric(
        "⚡ Margen Operativo", 
        f"{m_oper:.1f}%",
        delta=f"{delta_mo:.1f}%" if delta_mo else None
    )

k5, k6, k7, k8 = st.columns(4)

with k5:
    delta_gas = gas - kpis_anteriores['gastos'] if kpis_anteriores else None
    st.metric(
        "💸 Gastos Totales", 
        f"${gas:,.0f}",
        delta=f"${delta_gas:,.0f}" if delta_gas else None
    )

with k6:
    delta_mn = m_neto - kpis_anteriores['m_neto'] if kpis_anteriores else None
    st.metric(
        "🏆 Margen Neto", 
        f"{m_neto:.1f}%",
        delta=f"{delta_mn:.1f}%" if delta_mn else None
    )

with k7:
    st.metric(
        "🏛️ Impuestos", 
        f"${imp:,.0f}"
    )

with k8:
    st.metric(
        "🚀 CAGR Ingresos",
        f"{cagr_ingresos:.2f}%" if cagr_ingresos is not np.nan else "N/A",
        help="Tasa de Crecimiento Anual Compuesta de los ingresos totales."
    )

# --- Simulador de Escenarios ---
st.sidebar.markdown("---")
st.sidebar.markdown("### 🔬 Simulador de Escenarios")
st.sidebar.markdown(f"Ajustes sobre el año **{año_sel}**")

sim_ing_change = st.sidebar.slider(
    "Cambio en Ingresos (%)", -50, 50, 0,
    help="Ajusta el porcentaje de cambio para los ingresos totales."
)
sim_cos_change = st.sidebar.slider(
    "Cambio en Costos (%)", -50, 50, 0,
    help="Ajusta el porcentaje de cambio para los costos totales."
)
sim_gas_change = st.sidebar.slider(
    "Cambio en Gastos (%)", -50, 50, 0,
    help="Ajusta el porcentaje de cambio para los gastos totales."
)

# Calcular KPIs simulados
sim_ing = ing * (1 + sim_ing_change / 100)
sim_cos = cos * (1 + sim_cos_change / 100)
sim_gas = gas * (1 + sim_gas_change / 100)
sim_imp = imp # Asumimos impuestos constantes para simplificar

sim_margen_bruto = (sim_ing - sim_cos) / sim_ing * 100 if sim_ing else np.nan
sim_margen_operativo = (sim_ing - sim_cos - sim_gas) / sim_ing * 100 if sim_ing else np.nan
sim_utilidad_neta = sim_ing - sim_cos - sim_gas - sim_imp
sim_margen_neto = sim_utilidad_neta / sim_ing * 100 if sim_ing else np.nan

# Mostrar resultados del simulador si hay cambios
if any([sim_ing_change, sim_cos_change, sim_gas_change]):
    st.markdown("### 🔬 Resultados del Escenario Simulado")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("#### Resultado Real")
        st.metric("Utilidad Neta Real", f"${util_neta:,.0f}")
        st.metric("Margen Neto Real", f"{m_neto:.1f}%")

    with col2:
        st.markdown("#### Resultado Simulado")
        st.metric(
            "Utilidad Neta Simulada", 
            f"${sim_utilidad_neta:,.0f}",
            delta=f"${sim_utilidad_neta - util_neta:,.0f}"
        )
        st.metric(
            "Margen Neto Simulado", 
            f"{sim_margen_neto:.1f}%",
            delta=f"{sim_margen_neto - m_neto:.1f}%"
        )

# --- Gráficos comparativos mejorados ---
st.markdown("---")
st.markdown("### � Análisis Visual")

tab1, tab2, tab3 = st.tabs(["📊 Distribución Anual", "📈 Tendencias", "🎯 Comparativo"])

with tab1:
    st.markdown("#### Montos por categoría y año")
    fig_bar = px.bar(
        pivot,
        x="Año",
        y="Monto",
        color="Categoria",
        barmode="group",
        labels={"Monto": "Monto (MXN)", "Categoria": "Categoría"},
        title="",
        color_discrete_sequence=px.colors.qualitative.Set3
    )
    fig_bar.update_layout(
        height=500,
        showlegend=True,
        legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1)
    )
    st.plotly_chart(fig_bar, use_container_width=True)

with tab2:
    st.markdown("#### Participación porcentual por categoría")
    fig_line = px.line(
        df_merge,
        x="Año",
        y="Participacion_%",
        color="Categoria",
        markers=True,
        labels={"Participacion_%": "% del Total", "Categoria": "Categoría"},
        title="",
        color_discrete_sequence=px.colors.qualitative.Set2
    )
    fig_line.update_layout(
        height=500,
        showlegend=True,
        legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1)
    )
    st.plotly_chart(fig_line, use_container_width=True)

with tab3:
    st.markdown("#### Análisis de márgenes por año")
    # Calcular márgenes para todos los años
    margenes_por_año = []
    for año in años_disponibles:
        _, _, _, _, mb, mo, _, mn = calc_kpis(df, año)
        margenes_por_año.append({
            'Año': año,
            'Margen Bruto': mb,
            'Margen Operativo': mo,
            'Margen Neto': mn
        })
    
    df_margenes = pd.DataFrame(margenes_por_año)
    
    fig_margenes = px.line(
        df_margenes.melt(id_vars=['Año'], var_name='Tipo de Margen', value_name='Porcentaje'),
        x="Año",
        y="Porcentaje",
        color="Tipo de Margen",
        markers=True,
        title="",
        labels={"Porcentaje": "Porcentaje (%)", "Tipo de Margen": "Tipo de Margen"}
    )
    fig_margenes.update_layout(
        height=500,
        showlegend=True,
        legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1)
    )
    st.plotly_chart(fig_margenes, use_container_width=True)

# --- Tabla resumen mejorada ---
st.markdown("---")
st.markdown("### 📋 Datos Detallados")

if vista == "Global":
    st.markdown("#### 🌐 Vista Global - Resumen por Categoría")
    resumen = (
        df.groupby(["Año", "Categoria"])["Monto"]
        .sum()
        .reset_index()
        .sort_values(["Año", "Categoria"])
    )
    
    # Formatear la tabla
    resumen["Monto_Formateado"] = resumen["Monto"].apply(lambda x: f"${x:,.0f}")
    tabla_mostrar = resumen[["Año", "Categoria", "Monto_Formateado"]].rename(
        columns={"Monto_Formateado": "Monto"}
    )
    
    st.dataframe(
        tabla_mostrar, 
        use_container_width=True,
        height=400,
        hide_index=True
    )

elif vista == "Por Categoría":
    col_cat, col_info = st.columns([3, 1])
    
    with col_cat:
        st.markdown("#### 🏷️ Vista por Categoría")
        cat_sel = st.selectbox("Selecciona Categoría:", df["Categoria"].unique())
    
    with col_info:
        st.markdown("#### 📊 Estadísticas")
        cat_total = df[df["Categoria"] == cat_sel]["Monto"].sum()
        st.metric("Total Categoría", f"${cat_total:,.0f}")
    
    resumen = (
        df[df["Categoria"] == cat_sel]
        .groupby(["Año", "Subcategoria"])["Monto"]
        .sum()
        .reset_index()
        .sort_values(["Año", "Subcategoria"])
    )
    
    # Formatear la tabla
    resumen["Monto_Formateado"] = resumen["Monto"].apply(lambda x: f"${x:,.0f}")
    tabla_mostrar = resumen[["Año", "Subcategoria", "Monto_Formateado"]].rename(
        columns={"Monto_Formateado": "Monto"}
    )
    
    st.dataframe(
        tabla_mostrar, 
        use_container_width=True,
        height=400,
        hide_index=True
    )

else:  # Por Subcategoría
    col_sub, col_info = st.columns([3, 1])
    
    with col_sub:
        st.markdown("#### 🔍 Vista por Subcategoría")
        sub_sel = st.selectbox("Selecciona Subcategoría:", df["Subcategoria"].unique())
    
    with col_info:
        st.markdown("#### 📊 Estadísticas")
        sub_total = df[df["Subcategoria"] == sub_sel]["Monto"].sum()
        st.metric("Total Subcategoría", f"${sub_total:,.0f}")
    
    resumen = (
        df[df["Subcategoria"] == sub_sel]
        .sort_values(["Año", "Periodo"])
    )
    
    # Formatear la tabla
    resumen["Monto_Formateado"] = resumen["Monto"].apply(lambda x: f"${x:,.0f}")
    columnas_mostrar = ["Año", "Categoria", "Subcategoria", "Periodo", "Monto_Formateado"]
    tabla_mostrar = resumen[columnas_mostrar].rename(
        columns={"Monto_Formateado": "Monto"}
    )
    
    st.dataframe(
        tabla_mostrar, 
        use_container_width=True,
        height=400,
        hide_index=True
    )

# --- Footer mejorado ---
st.markdown("---")
col_footer1, col_footer2, col_footer3 = st.columns(3)

with col_footer1:
    st.markdown("**📊 Resumen del Análisis**")
    st.caption(f"Datos de {len(años_disponibles)} años • {len(df):,} registros")

with col_footer2:
    st.markdown("**🎯 Año Analizado**")
    st.caption(f"{año_sel} • Vista: {vista}")

with col_footer3:
    st.markdown("**⚡ SynAppsSys**")
    st.caption("© 2025 • Modelo financiero operativo")
