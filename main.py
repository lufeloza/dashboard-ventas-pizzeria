#!/usr/bin/env python3
"""
=================================================
DASHBOARD DE VENTAS PRO - PIZZERÍA
=================================================
Proyecto Portfolio - Edición Profesional
Construido con Python + Streamlit + Plotly
=================================================
"""

import streamlit as st
import pandas as pd
import plotly.express as px
from datetime import datetime
import data_manager as dm

# Configuración de página
st.set_page_config(
    page_title="Pizza Analytics Pro",
    page_icon="🍕",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Estilos Premium con Google Fonts e Glassmorphism
st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;600;800&display=swap');
    
    * {
        font-family: 'Inter', sans-serif;
    }
    
    .stApp {
        background: radial-gradient(circle at top right, #1e1e2f, #0f0f1a);
    }
    
    /* Efecto Glassmorphism para métricas */
    div[data-testid="stMetricValue"] {
        font-size: 2rem !important;
        font-weight: 800 !important;
    }
    
    div[data-testid="stMetric"] {
        background: rgba(255, 255, 255, 0.05);
        backdrop-filter: blur(10px);
        border: 1px solid rgba(255, 255, 255, 0.1);
        padding: 25px;
        border-radius: 20px;
        box-shadow: 0 8px 32px 0 rgba(0, 0, 0, 0.37);
        transition: transform 0.3s ease;
    }
    
    div[data-testid="stMetric"]:hover {
        transform: translateY(-5px);
        border-color: #FF6B6B;
    }

    /* Personalización de colores de métricas */
    [data-testid="stMetricLabel"] {
        color: #94a3b8 !important;
        text-transform: uppercase;
        letter-spacing: 1px;
        font-size: 0.8rem !important;
    }

    /* Botones y otros inputs */
    .stDownloadButton > button {
        border-radius: 12px !important;
        background-color: #FF6B6B !important;
        color: white !important;
        border: none !important;
        padding: 10px 24px !important;
        font-weight: 600 !important;
    }
    
    .stDownloadButton > button:hover {
        box-shadow: 0 0 15px rgba(255, 107, 107, 0.4);
    }
    
    hr {
        border: 0;
        height: 1px;
        background: linear-gradient(to right, transparent, rgba(255,255,255,0.1), transparent);
        margin: 2rem 0;
    }
    </style>
""", unsafe_allow_html=True)

# Paleta de colores consistente
COLORS = {
    'primary': '#FF6B6B',
    'secondary': '#4ECDC4',
    'accent': '#FFE66D',
    'gradient': ['#FF6B6B', '#FF8E53', '#FFC857', '#4ECDC4', '#45B7D1']
}

# --- BARRA LATERAL ---
with st.sidebar:
    st.title("🍕 Pizza Pro")
    st.markdown("### Configuración de Datos")
    
    # Selector de fuente de datos
    fuente_datos = st.radio(
        "Fuente de datos:",
        ["Datos de Ejemplo", "Subir mi archivo (CSV/Excel)"],
        index=0
    )
    
    df_raw = pd.DataFrame()
    mensaje_carga = ""
    
    @st.cache_data(show_spinner="Cargando datos...")
    def get_example_data():
        return dm.obtener_datos_ejemplo()

    @st.cache_data(show_spinner="Procesando archivo...")
    def get_processed_file(file):
        return dm.procesar_archivo(file)
    
    if fuente_datos == "Datos de Ejemplo":
        df_raw = get_example_data()
        st.success("✅ Usando datos de simulación")
    else:
        archivo = st.file_uploader("Cargar archivo", type=['csv', 'xlsx'])
        if archivo:
            df_raw, mensaje_carga = get_processed_file(archivo)
            if df_raw is not None:
                st.success(f"✅ {mensaje_carga}")
            else:
                st.error(f"❌ {mensaje_carga}")
                st.stop()
        else:
            st.info("💡 Por favor, sube un archivo para continuar.")
            st.stop()

    st.markdown("---")
    st.subheader("📅 Filtros")
    
    fecha_min = df_raw['order_date'].min().date()
    fecha_max = df_raw['order_date'].max().date()
    
    rango_fechas = st.date_input(
        "Rango de fechas",
        value=(fecha_min, fecha_max),
        min_value=fecha_min,
        max_value=fecha_max
    )
    
    categorias_sel = st.multiselect(
        "Categoría",
        options=df_raw['pizza_category'].unique(),
        default=df_raw['pizza_category'].unique()
    )
    
    tamanos_sel = st.multiselect(
        "Tamaño",
        options=df_raw['pizza_size'].unique(),
        default=df_raw['pizza_size'].unique()
    )

# --- PROCESAMIENTO ---
df_filtrado = df_raw[
    (df_raw['pizza_category'].isin(categorias_sel)) &
    (df_raw['pizza_size'].isin(tamanos_sel))
].copy()

if len(rango_fechas) == 2:
    df_filtrado = df_filtrado[
        (df_filtrado['order_date'] >= pd.to_datetime(rango_fechas[0])) &
        (df_filtrado['order_date'] <= pd.to_datetime(rango_fechas[1]) + pd.Timedelta(days=1))
    ].copy()

# Insights Automáticos
insights = dm.obtener_insights(df_filtrado)

# --- DASHBOARD PRINCIPAL ---
st.title("📊 Dashboard de Ventas Inteligente")
st.markdown(f"**Periodo:** `{df_filtrado['order_date'].min().strftime('%d/%m/%Y')}` - `{df_filtrado['order_date'].max().strftime('%d/%m/%Y')}`")

st.markdown("---")

# KPIs Principales
total_ventas = df_filtrado['total_price'].sum()
total_pedidos = df_filtrado['order_id'].nunique() if 'order_id' in df_filtrado.columns else len(df_filtrado)
total_pizzas = df_filtrado['quantity'].sum()
ticket_promedio = total_ventas / total_pedidos if total_pedidos > 0 else 0

kpi1, kpi2, kpi3, kpi4 = st.columns(4)
kpi1.metric("💰 Ventas Totales", f"${total_ventas:,.2f}")
kpi2.metric("📦 Pedidos", f"{total_pedidos:,}")
kpi3.metric("🍕 Pizzas Vendidas", f"{total_pizzas:,}")
kpi4.metric("🎫 Ticket Promedio", f"${ticket_promedio:.2f}")

# --- SECCIÓN DE INSIGHTS (NUEVO) ---
with st.expander("✨ Insights Inteligentes del Negocio", expanded=True):
    icon1, icon2, icon3 = st.columns(3)
    with icon1:
        st.write(f"🏆 **Producto Estrella:** {insights.get('mejor_pizza', 'N/A')}")
    with icon2:
        st.write(f"🔥 **Categoría Top:** {insights.get('categoria_top', 'N/A')}")
    with icon3:
        st.write(f"📅 **Día con Más Demanda:** {insights.get('dia_top', 'N/A')}")

st.markdown("---")

# Gráficos Principales
col_main_1, col_main_2 = st.columns([2, 1])

with col_main_1:
    st.subheader("📈 Tendencia de Ventas Mensuales")
    df_filtrado['year_month'] = df_filtrado['order_date'].dt.to_period('M').astype(str)
    ventas_mes = df_filtrado.groupby('year_month')['total_price'].sum().reset_index()
    
    fig_mensual = px.bar(
        ventas_mes, x='year_month', y='total_price',
        color='total_price', color_continuous_scale=COLORS['gradient'],
        labels={'total_price': 'Ventas ($)', 'year_month': 'Mes'}
    )
    fig_mensual.update_layout(paper_bgcolor='rgba(0,0,0,0)', plot_bgcolor='rgba(0,0,0,0)', font_color='#ECF0F1')
    st.plotly_chart(fig_mensual, use_container_width=True)

with col_main_2:
    st.subheader("🍕 Ventas por Categoría")
    ventas_cat = df_filtrado.groupby('pizza_category')['total_price'].sum().reset_index()
    fig_cat = px.pie(
        ventas_cat, values='total_price', names='pizza_category',
        color_discrete_sequence=COLORS['gradient'], hole=0.5
    )
    fig_cat.update_layout(paper_bgcolor='rgba(0,0,0,0)', plot_bgcolor='rgba(0,0,0,0)', font_color='#ECF0F1')
    st.plotly_chart(fig_cat, use_container_width=True)

st.markdown("---")

# Análisis Detallado
col_det_1, col_det_2 = st.columns(2)

with col_det_1:
    st.subheader("📅 Ventas por Día de la Semana")
    df_filtrado['dia_semana'] = df_filtrado['order_date'].dt.day_name()
    dias_orden = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']
    ventas_dia = df_filtrado.groupby('dia_semana')['total_price'].sum().reindex(dias_orden).reset_index()
    
    fig_dias = px.line(
        ventas_dia, x='dia_semana', y='total_price',
        markers=True, line_shape='spline',
        color_discrete_sequence=[COLORS['primary']]
    )
    fig_dias.update_layout(paper_bgcolor='rgba(0,0,0,0)', plot_bgcolor='rgba(0,0,0,0)', font_color='#ECF0F1')
    st.plotly_chart(fig_dias, use_container_width=True)

with col_det_2:
    st.subheader("🏆 Top 10 Pizzas más Vendidas")
    top_pizzas = df_filtrado.groupby('pizza_name')['quantity'].sum().nlargest(10).reset_index()
    fig_top = px.bar(
        top_pizzas, y='pizza_name', x='quantity',
        orientation='h', color='quantity',
        color_continuous_scale=COLORS['gradient']
    )
    fig_top.update_layout(paper_bgcolor='rgba(0,0,0,0)', plot_bgcolor='rgba(0,0,0,0)', font_color='#ECF0F1')
    st.plotly_chart(fig_top, use_container_width=True)

st.markdown("---")

# Tabla de Datos y Descarga
st.subheader("📋 Explorador de Datos")
st.dataframe(df_filtrado.drop(columns=['year_month', 'dia_semana']).sort_values('order_date', ascending=False), use_container_width=True)

csv = df_filtrado.to_csv(index=False).encode('utf-8')
st.download_button(
    label="📥 Descargar Reporte CSV",
    data=csv,
    file_name='reporte_ventas_pizza.csv',
    mime='text/csv',
)

st.markdown(
    """
    <div style='text-align: center; color: #64748b; padding-top: 50px;'>
        <p>🚀 Pizza Analytics Pro v2.0 | Desarrollado para Portafolio Profesional</p>
    </div>
    """, 
    unsafe_allow_html=True
)
