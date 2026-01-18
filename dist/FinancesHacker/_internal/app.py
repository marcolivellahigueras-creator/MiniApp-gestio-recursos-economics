import streamlit as st
import pandas as pd
import plotly.express as px 
from parsers import normalitzar_dades
from categorizer import aplicar_categories

# --- CONFIGURACIÓ DE PÀGINA ---
st.set_page_config(
    page_title="Finances Hacker",
    layout="wide",
    page_icon="💸"
)

# Estil CSS personalitzat per fer-ho més maco
st.markdown("""
<style>
    .metric-card {
        background-color: #f0f2f6;
        border-radius: 10px;
        padding: 20px;
        text-align: center;
    }
</style>
""", unsafe_allow_html=True)

st.title("💸 Les Meves Finances Privades")

# --- SIDEBAR (CONFIGURACIÓ I FILTRES) ---
with st.sidebar:
    st.header("📂 Dades")
    banc_triat = st.selectbox(
        "Format del Banc:",
        ["Imagin / CaixaBank", "Prova / Estàndard"]
    )
    uploaded_file = st.file_uploader("Arrossega l'Excel aquí", type=['xlsx', 'csv'])
    
    st.markdown("---")
    st.header("🔍 Filtres Visuals")
    st.info("Primer puja un fitxer per activar els filtres.")

# --- APP PRINCIPAL ---
if uploaded_file:
    try:
        # 1. Carregar i Processar
        if uploaded_file.name.endswith('.csv'):
            df_raw = pd.read_csv(uploaded_file, sep=None, engine='python')
        else:
            df_raw = pd.read_excel(uploaded_file)

        df_net = normalitzar_dades(df_raw, banc_triat)
        
        if not df_net.empty:
            df_final = aplicar_categories(df_net)

            # --- FILTRES DINÀMICS (ARA QUE TENIM DADES) ---
            with st.sidebar:
                # 1. Filtre de Dates
                min_date = df_final['data'].min()
                max_date = df_final['data'].max()
                
                date_range = st.date_input(
                    "Selecciona període:",
                    value=(min_date, max_date),
                    min_value=min_date,
                    max_value=max_date
                )
                
                # 2. Filtre de Categories
                categories_disponibles = sorted(df_final['categoria'].unique())
                cats_seleccionades = st.multiselect(
                    "Filtrar per Categories:",
                    categories_disponibles,
                    default=categories_disponibles
                )

            # APLIQUEM ELS FILTRES A LES DADES
            mask_dates = (df_final['data'].dt.date >= date_range[0]) & (df_final['data'].dt.date <= date_range[1])
            mask_cats = df_final['categoria'].isin(cats_seleccionades)
            
            df_filtered = df_final[mask_dates & mask_cats]

            # --- KPI's PRINCIPALS ---
            total_ingressos = df_filtered[df_filtered['import'] > 0]['import'].sum()
            total_despeses = df_filtered[df_filtered['import'] < 0]['import'].sum()
            estalvi = total_ingressos + total_despeses 

            # Mostrem mètriques en 3 columnes maques
            col1, col2, col3 = st.columns(3)
            col1.metric("💰 Ingressos", f"{total_ingressos:,.2f} €")
            col2.metric("💸 Despeses", f"{total_despeses:,.2f} €", delta_color="inverse")
            col3.metric("🐷 Estalvi Real", f"{estalvi:,.2f} €", 
                        delta=f"{(estalvi/total_ingressos)*100:.1f}%" if total_ingressos > 0 else None)

            st.markdown("---")

            # --- ORGANITZACIÓ EN PESTANYES (TABS) ---
            tab1, tab2, tab3 = st.tabs(["📊 Visió General", "📈 Evolució Temporal", "🔎 Detall Moviments"])

            # PESTANYA 1: VISIÓ GENERAL (CATEGORIES I TOP VENDORS)
            with tab1:
                col_grafic, col_top = st.columns([2, 1])
                
                with col_grafic:
                    st.subheader("On van els teus diners?")
                    df_despeses = df_filtered[df_filtered['import'] < 0].copy()
                    df_despeses['import_abs'] = df_despeses['import'].abs()
                    
                    if not df_despeses.empty:
                        df_agrupat = df_despeses.groupby('categoria')['import_abs'].sum().reset_index()
                        
                        fig = px.pie(df_agrupat, values='import_abs', names='categoria', 
                                     hole=0.4, color_discrete_sequence=px.colors.qualitative.Prism)
                        st.plotly_chart(fig, use_container_width=True)
                    else:
                        st.info("No hi ha despeses en aquest filtre.")

                with col_top:
                    st.subheader("🏆 Top 5 Vampirs")
                    st.caption("Qui s'emporta més diners teus?")
                    # Agrupem per CONCEPTE (nom de l'empresa), no per categoria
                    df_vendors = df_despeses.groupby('concepte')['import'].sum().reset_index()
                    df_vendors = df_vendors.sort_values('import', ascending=True).head(5) # Els més negatius
                    
                    # Taula simple
                    st.dataframe(
                        df_vendors.style.format({"import": "{:,.2f} €"}),
                        use_container_width=True,
                        hide_index=True
                    )

            # PESTANYA 2: EVOLUCIÓ (LINE CHART)
            with tab2:
                st.subheader("💸 Ritme de Despesa Diari")
                # Agrupem per dia
                df_diari = df_filtered.groupby('data')['import'].sum().reset_index()
                
                # Gràfic de línia
                fig_line = px.bar(df_diari, x='data', y='import', 
                                   color='import',
                                   color_continuous_scale=['red', 'green'])
                st.plotly_chart(fig_line, use_container_width=True)

            # PESTANYA 3: DADES EN BRUT
            with tab3:
                st.subheader("📋 Llistat Complet")
                
                # Buscador de text
                text_search = st.text_input("🔍 Buscar moviment concret (Ex: 'Zara')")
                
                df_display = df_filtered
                if text_search:
                    df_display = df_display[df_display['concepte'].str.contains(text_search, case=False)]

                st.dataframe(
                    df_display[['data', 'concepte', 'categoria', 'import']].style.format({"import": "{:,.2f} €"}), 
                    use_container_width=True,
                    height=500
                )

        else:
            st.error("No hi ha dades per mostrar.")

    except Exception as e:
        st.error(f"Error processant: {e}")