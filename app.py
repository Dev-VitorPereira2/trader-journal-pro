"""
Trader Journal Pro — Diário de Trader Profissional
Entrypoint principal do Streamlit.
"""
import streamlit as st
from ui.design_system import inject_design_system
from database.init_db import init_db
from pages import dashboard, nova_operacao, historico, estatisticas, psicologia, configuracoes

# ── Configuração da página ── #
st.set_page_config(
    page_title="Trader Journal Pro",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded",
)

inject_design_system()

# ── Tema Dark personalizado via CSS ── #
st.markdown(
    """
    <style>
        /* Sidebar */
        [data-testid="stSidebar"] {
            background-color: #0E1117;
            border-right: 1px solid #1A1D27;
        }
        /* Fundo principal */
        .main .block-container {
            background-color: #0E1117;
            padding-top: 2rem;
        }
        /* Botões primários */
        .stButton > button[kind="primary"] {
            background-color: #3A86FF;
            color: white;
            border: none;
            border-radius: 8px;
            font-weight: 600;
        }
        .stButton > button[kind="primary"]:hover {
            background-color: #2563EB;
        }
        /* Inputs */
        .stTextInput > div > div > input,
        .stNumberInput > div > div > input,
        .stTextArea > div > div > textarea {
            background-color: #1A1D27;
            border: 1px solid #2A2D3A;
            color: #FAFAFA;
            border-radius: 8px;
        }
        /* Select boxes */
        .stSelectbox > div > div {
            background-color: #1A1D27;
            border: 1px solid #2A2D3A;
            color: #FAFAFA;
            border-radius: 8px;
        }
        /* Métricas */
        [data-testid="stMetric"] {
            background-color: #1A1D27;
            border-radius: 12px;
            padding: 16px;
        }
        /* DataFrames */
        [data-testid="stDataFrame"] {
            border-radius: 8px;
        }
        /* Esconder footer do Streamlit */
        footer { visibility: hidden; }
        #MainMenu { visibility: hidden; }
    </style>
    """,
    unsafe_allow_html=True,
)

# ── Inicializar banco na primeira execução ── #
@st.cache_resource
def inicializar_banco():
    try:
        init_db()
        return True
    except Exception as e:
        st.error(f"Erro ao conectar ao banco de dados: {e}")
        st.stop()
        return False

inicializar_banco()

# ── Sidebar / Navegação ── #
with st.sidebar:
    st.markdown(
        """
        <div style="text-align:center; padding: 20px 0 10px 0;">
            <h1 style="font-size:28px; color:#3A86FF; margin:0;">📊</h1>
            <h2 style="font-size:18px; color:#FAFAFA; margin:4px 0 0 0; font-weight:700;">
                Trader Journal Pro
            </h2>
            <p style="font-size:12px; color:#8B8D97; margin:4px 0 0 0;">
                Diário de Trading Profissional
            </p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.divider()

    PAGES = {
        "📊 Dashboard": "dashboard",
        "➕ Nova Operação": "nova_operacao",
        "📂 Histórico": "historico",
        "📈 Estatísticas": "estatisticas",
        "🧠 Psicologia": "psicologia",
        "⚙️ Configurações": "configuracoes",
    }

    if "pagina_atual" not in st.session_state:
        st.session_state["pagina_atual"] = "dashboard"

    for label, key in PAGES.items():
        is_active = st.session_state["pagina_atual"] == key
        btn_type = "primary" if is_active else "secondary"
        if st.button(label, use_container_width=True, type=btn_type, key=f"nav_{key}"):
            st.session_state["pagina_atual"] = key
            st.rerun()

    st.divider()

    # Mini KPI na sidebar
    try:
        from database.connection import get_db_session
        from services.analytics_service import AnalyticsService
        with get_db_session() as session:
            analytics = AnalyticsService(session)
            kpis = analytics.get_kpis()
            total_ops = kpis["total_operacoes"]
            resultado = kpis["resultado_liquido"]
            taxa = kpis["taxa_acerto"]

        resultado_color = "#00C896" if resultado >= 0 else "#FF4D6D"
        st.markdown(
            f"""
            <div style="background:#1A1D27; border-radius:10px; padding:14px; text-align:center;">
                <p style="color:#8B8D97; font-size:11px; margin:0;">Total de Operações</p>
                <p style="color:#FAFAFA; font-size:20px; font-weight:700; margin:2px 0;">{total_ops}</p>
                <p style="color:#8B8D97; font-size:11px; margin:0;">Resultado Líquido</p>
                <p style="color:{resultado_color}; font-size:20px; font-weight:700; margin:2px 0;">R$ {resultado:,.2f}</p>
                <p style="color:#8B8D97; font-size:11px; margin:0;">Taxa de Acerto</p>
                <p style="color:#FFD60A; font-size:20px; font-weight:700; margin:2px 0;">{taxa}%</p>
            </div>
            """,
            unsafe_allow_html=True,
        )
    except Exception:
        pass

# ── Renderizar página atual ── #
pagina = st.session_state.get("pagina_atual", "dashboard")

PAGE_MAP = {
    "dashboard": dashboard.render,
    "nova_operacao": nova_operacao.render,
    "historico": historico.render,
    "estatisticas": estatisticas.render,
    "psicologia": psicologia.render,
    "configuracoes": configuracoes.render,
}

render_fn = PAGE_MAP.get(pagina, dashboard.render)
render_fn()
