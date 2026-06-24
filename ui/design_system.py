"""
Trader Journal Pro — Design System
UI premium estilo fintech: dark, glassmorphism, tipografia Inter, neon suave.
"""

DESIGN_SYSTEM_CSS = """
<style>
/* ═══════════════════════════════════════════
   IMPORTS
═══════════════════════════════════════════ */
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&family=JetBrains+Mono:wght@400;500&display=swap');

/* ═══════════════════════════════════════════
   CSS TOKENS
═══════════════════════════════════════════ */
:root {
  /* Cores base */
  --bg-void:        #060810;
  --bg-base:        #0A0D18;
  --bg-surface:     #0F1322;
  --bg-elevated:    #141828;
  --bg-overlay:     #1A1F35;
  --bg-hover:       #1E2440;

  /* Neon accents */
  --neon-blue:      #3B82F6;
  --neon-blue-dim:  #1D4ED8;
  --neon-cyan:      #06B6D4;
  --neon-green:     #10B981;
  --neon-green-dim: #059669;
  --neon-red:       #EF4444;
  --neon-red-dim:   #DC2626;
  --neon-amber:     #F59E0B;
  --neon-purple:    #8B5CF6;

  /* Glow */
  --glow-blue:      0 0 20px rgba(59,130,246,0.18), 0 0 40px rgba(59,130,246,0.08);
  --glow-green:     0 0 20px rgba(16,185,129,0.18), 0 0 40px rgba(16,185,129,0.08);
  --glow-red:       0 0 20px rgba(239,68,68,0.18),  0 0 40px rgba(239,68,68,0.08);
  --glow-cyan:      0 0 20px rgba(6,182,212,0.18),  0 0 40px rgba(6,182,212,0.08);

  /* Borders */
  --border-subtle:  rgba(255,255,255,0.04);
  --border-default: rgba(255,255,255,0.07);
  --border-strong:  rgba(255,255,255,0.12);
  --border-blue:    rgba(59,130,246,0.3);
  --border-green:   rgba(16,185,129,0.3);
  --border-red:     rgba(239,68,68,0.3);

  /* Texto */
  --text-primary:   #F1F5F9;
  --text-secondary: #94A3B8;
  --text-muted:     #475569;
  --text-blue:      #93C5FD;
  --text-green:     #6EE7B7;
  --text-red:       #FCA5A5;
  --text-amber:     #FCD34D;

  /* Glassmorphism */
  --glass-bg:       rgba(15,19,34,0.7);
  --glass-border:   rgba(255,255,255,0.07);
  --glass-blur:     blur(20px);

  /* Tipografia */
  --font-main:      'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
  --font-mono:      'JetBrains Mono', 'Fira Code', monospace;

  /* Espaçamento base 8px */
  --space-1: 4px;
  --space-2: 8px;
  --space-3: 12px;
  --space-4: 16px;
  --space-5: 20px;
  --space-6: 24px;
  --space-8: 32px;
  --space-10: 40px;

  /* Raios */
  --radius-sm: 6px;
  --radius-md: 10px;
  --radius-lg: 14px;
  --radius-xl: 20px;

  /* Transições */
  --transition-fast:   150ms cubic-bezier(0.4, 0, 0.2, 1);
  --transition-normal: 250ms cubic-bezier(0.4, 0, 0.2, 1);
  --transition-slow:   400ms cubic-bezier(0.4, 0, 0.2, 1);
}

/* ═══════════════════════════════════════════
   RESET & BASE
═══════════════════════════════════════════ */
*, *::before, *::after { box-sizing: border-box; }

html, body, [data-testid="stAppViewContainer"],
[data-testid="stApp"], .main {
  font-family: var(--font-main) !important;
  background-color: var(--bg-base) !important;
  color: var(--text-primary) !important;
}

/* Esconder chrome padrão do Streamlit */
footer, #MainMenu, [data-testid="stToolbar"],
header[data-testid="stHeader"] { display: none !important; }

/* ═══════════════════════════════════════════
   LAYOUT PRINCIPAL
═══════════════════════════════════════════ */
.main .block-container {
  padding: 1.5rem 2rem 4rem !important;
  max-width: 1400px !important;
  background: transparent !important;
}

/* Linha de topo decorativa */
.main .block-container::before {
  content: '';
  display: block;
  height: 1px;
  background: linear-gradient(90deg, transparent, var(--neon-blue), var(--neon-cyan), transparent);
  margin-bottom: 2rem;
  opacity: 0.4;
}

/* ═══════════════════════════════════════════
   SIDEBAR PREMIUM
═══════════════════════════════════════════ */
[data-testid="stSidebar"] {
  background: var(--bg-surface) !important;
  border-right: 1px solid var(--border-subtle) !important;
  width: 240px !important;
  transition: width var(--transition-normal) !important;
}

[data-testid="stSidebar"] > div:first-child {
  padding: 0 !important;
  background: transparent !important;
}

[data-testid="stSidebarContent"] {
  padding: 0 !important;
  background: transparent !important;
}

/* Linha lateral esquerda neon */
[data-testid="stSidebar"]::before {
  content: '';
  position: absolute;
  top: 0; left: 0; bottom: 0;
  width: 2px;
  background: linear-gradient(180deg, transparent, var(--neon-blue), var(--neon-cyan), transparent);
  opacity: 0.5;
  z-index: 10;
}

/* ═══════════════════════════════════════════
   SIDEBAR — BOTÕES DE NAVEGAÇÃO
═══════════════════════════════════════════ */
[data-testid="stSidebar"] .stButton > button {
  width: 100% !important;
  text-align: left !important;
  background: transparent !important;
  border: none !important;
  border-radius: 0 !important;
  color: var(--text-secondary) !important;
  font-family: var(--font-main) !important;
  font-size: 13.5px !important;
  font-weight: 500 !important;
  letter-spacing: 0.01em !important;
  padding: 11px 20px !important;
  margin: 1px 0 !important;
  transition: all var(--transition-fast) !important;
  border-left: 2px solid transparent !important;
  position: relative !important;
}

[data-testid="stSidebar"] .stButton > button:hover {
  background: var(--bg-hover) !important;
  color: var(--text-primary) !important;
  border-left: 2px solid var(--neon-blue) !important;
}

[data-testid="stSidebar"] .stButton > button[kind="primary"] {
  background: linear-gradient(90deg, rgba(59,130,246,0.12), transparent) !important;
  color: var(--text-blue) !important;
  border-left: 2px solid var(--neon-blue) !important;
  font-weight: 600 !important;
}

[data-testid="stSidebar"] .stButton > button[kind="primary"]::after {
  content: '';
  position: absolute;
  right: 0; top: 0; bottom: 0;
  width: 30px;
  background: linear-gradient(270deg, rgba(59,130,246,0.06), transparent);
}

/* ═══════════════════════════════════════════
   TIPOGRAFIA
═══════════════════════════════════════════ */
h1 {
  font-size: 26px !important;
  font-weight: 700 !important;
  letter-spacing: -0.02em !important;
  color: var(--text-primary) !important;
  margin-bottom: 4px !important;
  line-height: 1.2 !important;
}

h2 {
  font-size: 18px !important;
  font-weight: 600 !important;
  letter-spacing: -0.01em !important;
  color: var(--text-primary) !important;
  margin: 0 !important;
}

h3 {
  font-size: 14px !important;
  font-weight: 600 !important;
  text-transform: uppercase !important;
  letter-spacing: 0.08em !important;
  color: var(--text-muted) !important;
}

p, span, label, div {
  font-family: var(--font-main) !important;
}

/* Subtítulo de página */
[data-testid="stMarkdownContainer"] > p:first-child {
  color: var(--text-secondary) !important;
  font-size: 14px !important;
  margin-top: -4px !important;
}

/* ═══════════════════════════════════════════
   INPUTS PREMIUM
═══════════════════════════════════════════ */
.stTextInput > div > div > input,
.stNumberInput > div > div > input,
.stTextArea > div > div > textarea,
.stDateInput > div > div > input,
.stTimeInput > div > div > input {
  background: var(--bg-elevated) !important;
  border: 1px solid var(--border-default) !important;
  border-radius: var(--radius-md) !important;
  color: var(--text-primary) !important;
  font-family: var(--font-main) !important;
  font-size: 14px !important;
  padding: 10px 14px !important;
  transition: border-color var(--transition-fast), box-shadow var(--transition-fast) !important;
}

.stTextInput > div > div > input:focus,
.stNumberInput > div > div > input:focus,
.stTextArea > div > div > textarea:focus {
  border-color: var(--border-blue) !important;
  box-shadow: 0 0 0 3px rgba(59,130,246,0.1) !important;
  outline: none !important;
}

/* Placeholder */
.stTextInput > div > div > input::placeholder { color: var(--text-muted) !important; }

/* Labels */
.stTextInput label, .stNumberInput label,
.stTextArea label, .stSelectbox label,
.stDateInput label, .stTimeInput label,
.stCheckbox label {
  color: var(--text-secondary) !important;
  font-size: 12px !important;
  font-weight: 500 !important;
  text-transform: uppercase !important;
  letter-spacing: 0.06em !important;
  margin-bottom: 4px !important;
}

/* Select */
.stSelectbox > div > div {
  background: var(--bg-elevated) !important;
  border: 1px solid var(--border-default) !important;
  border-radius: var(--radius-md) !important;
  color: var(--text-primary) !important;
  font-size: 14px !important;
}

.stSelectbox > div > div:focus-within {
  border-color: var(--border-blue) !important;
  box-shadow: 0 0 0 3px rgba(59,130,246,0.1) !important;
}

/* ═══════════════════════════════════════════
   BOTÕES PREMIUM
═══════════════════════════════════════════ */
.stButton > button {
  font-family: var(--font-main) !important;
  font-weight: 500 !important;
  font-size: 13.5px !important;
  letter-spacing: 0.01em !important;
  border-radius: var(--radius-md) !important;
  padding: 10px 20px !important;
  transition: all var(--transition-fast) !important;
  border: 1px solid var(--border-default) !important;
  background: var(--bg-elevated) !important;
  color: var(--text-secondary) !important;
}

.stButton > button:hover {
  border-color: var(--border-strong) !important;
  color: var(--text-primary) !important;
  background: var(--bg-overlay) !important;
  transform: translateY(-1px) !important;
}

.stButton > button[kind="primary"] {
  background: linear-gradient(135deg, var(--neon-blue), var(--neon-cyan)) !important;
  color: white !important;
  border: none !important;
  font-weight: 600 !important;
  box-shadow: 0 4px 15px rgba(59,130,246,0.25) !important;
}

.stButton > button[kind="primary"]:hover {
  box-shadow: 0 6px 20px rgba(59,130,246,0.4) !important;
  transform: translateY(-2px) !important;
}

/* ═══════════════════════════════════════════
   DATAFRAME / TABELAS
═══════════════════════════════════════════ */
[data-testid="stDataFrame"] {
  border: 1px solid var(--border-default) !important;
  border-radius: var(--radius-lg) !important;
  overflow: hidden !important;
  background: var(--bg-surface) !important;
}

[data-testid="stDataFrame"] table {
  background: transparent !important;
}

[data-testid="stDataFrame"] th {
  background: var(--bg-elevated) !important;
  color: var(--text-muted) !important;
  font-size: 11px !important;
  font-weight: 600 !important;
  text-transform: uppercase !important;
  letter-spacing: 0.06em !important;
  border-bottom: 1px solid var(--border-subtle) !important;
  padding: 10px 14px !important;
}

[data-testid="stDataFrame"] td {
  color: var(--text-primary) !important;
  font-size: 13.5px !important;
  border-bottom: 1px solid var(--border-subtle) !important;
  padding: 9px 14px !important;
  font-family: var(--font-mono) !important;
}

[data-testid="stDataFrame"] tr:hover td {
  background: var(--bg-hover) !important;
}

/* ═══════════════════════════════════════════
   FORMULÁRIO / FORM
═══════════════════════════════════════════ */
[data-testid="stForm"] {
  background: var(--bg-surface) !important;
  border: 1px solid var(--border-default) !important;
  border-radius: var(--radius-xl) !important;
  padding: 28px !important;
}

/* Divider dentro do form */
[data-testid="stForm"] hr {
  border: none !important;
  border-top: 1px solid var(--border-subtle) !important;
  margin: 20px 0 !important;
}

/* ═══════════════════════════════════════════
   ALERTS / MENSAGENS
═══════════════════════════════════════════ */
[data-testid="stAlert"] {
  border-radius: var(--radius-md) !important;
  border: none !important;
  font-size: 14px !important;
}

.stSuccess { background: rgba(16,185,129,0.08) !important; border-left: 3px solid var(--neon-green) !important; }
.stError   { background: rgba(239,68,68,0.08)  !important; border-left: 3px solid var(--neon-red)   !important; }
.stWarning { background: rgba(245,158,11,0.08) !important; border-left: 3px solid var(--neon-amber) !important; }
.stInfo    { background: rgba(59,130,246,0.08) !important; border-left: 3px solid var(--neon-blue)  !important; }

/* ═══════════════════════════════════════════
   TABS
═══════════════════════════════════════════ */
.stTabs [data-baseweb="tab-list"] {
  background: var(--bg-surface) !important;
  border: 1px solid var(--border-default) !important;
  border-radius: var(--radius-lg) !important;
  padding: 4px !important;
  gap: 2px !important;
}

.stTabs [data-baseweb="tab"] {
  background: transparent !important;
  border-radius: var(--radius-md) !important;
  color: var(--text-secondary) !important;
  font-weight: 500 !important;
  font-size: 13.5px !important;
  padding: 8px 16px !important;
  border: none !important;
}

.stTabs [aria-selected="true"] {
  background: var(--bg-overlay) !important;
  color: var(--text-primary) !important;
  border-bottom: none !important;
}

/* ═══════════════════════════════════════════
   EXPANDER
═══════════════════════════════════════════ */
[data-testid="stExpander"] {
  background: var(--bg-surface) !important;
  border: 1px solid var(--border-default) !important;
  border-radius: var(--radius-lg) !important;
}

[data-testid="stExpander"] summary {
  color: var(--text-primary) !important;
  font-weight: 500 !important;
}

/* ═══════════════════════════════════════════
   CHECKBOX
═══════════════════════════════════════════ */
.stCheckbox > label {
  color: var(--text-secondary) !important;
  font-size: 14px !important;
}

/* ═══════════════════════════════════════════
   FILE UPLOADER
═══════════════════════════════════════════ */
[data-testid="stFileUploader"] {
  background: var(--bg-elevated) !important;
  border: 1px dashed var(--border-strong) !important;
  border-radius: var(--radius-lg) !important;
  padding: 20px !important;
  transition: border-color var(--transition-fast) !important;
}

[data-testid="stFileUploader"]:hover {
  border-color: var(--border-blue) !important;
  background: rgba(59,130,246,0.04) !important;
}

/* ═══════════════════════════════════════════
   PLOTLY CHARTS
═══════════════════════════════════════════ */
[data-testid="stPlotlyChart"] {
  background: var(--bg-surface) !important;
  border: 1px solid var(--border-default) !important;
  border-radius: var(--radius-lg) !important;
  padding: 4px !important;
  transition: box-shadow var(--transition-normal) !important;
}

[data-testid="stPlotlyChart"]:hover {
  box-shadow: 0 4px 24px rgba(0,0,0,0.4) !important;
}

/* ═══════════════════════════════════════════
   DIVISOR
═══════════════════════════════════════════ */
hr {
  border: none !important;
  border-top: 1px solid var(--border-subtle) !important;
  margin: 16px 0 !important;
}

/* ═══════════════════════════════════════════
   SCROLLBAR
═══════════════════════════════════════════ */
::-webkit-scrollbar { width: 4px; height: 4px; }
::-webkit-scrollbar-track { background: var(--bg-base); }
::-webkit-scrollbar-thumb { background: var(--bg-overlay); border-radius: 4px; }
::-webkit-scrollbar-thumb:hover { background: var(--border-strong); }

/* ═══════════════════════════════════════════
   RESPONSIVIDADE MOBILE
═══════════════════════════════════════════ */
@media (max-width: 768px) {
  .main .block-container {
    padding: 1rem !important;
  }

  [data-testid="stSidebar"] {
    width: 100% !important;
    min-height: auto !important;
    position: fixed !important;
    bottom: 0 !important;
    left: 0 !important;
    right: 0 !important;
    top: auto !important;
    height: 60px !important;
    border-right: none !important;
    border-top: 1px solid var(--border-default) !important;
    z-index: 999 !important;
    overflow: hidden !important;
    display: flex !important;
    flex-direction: row !important;
  }

  [data-testid="stSidebar"] .stButton > button {
    padding: 8px 10px !important;
    font-size: 10px !important;
    text-align: center !important;
    border-left: none !important;
    border-top: 2px solid transparent !important;
  }

  [data-testid="stSidebar"] .stButton > button[kind="primary"] {
    border-left: none !important;
    border-top: 2px solid var(--neon-blue) !important;
  }

  .main .block-container::before { display: none; }

  h1 { font-size: 22px !important; }
  h2 { font-size: 16px !important; }
}

/* ═══════════════════════════════════════════
   ANIMAÇÕES
═══════════════════════════════════════════ */
@keyframes fadeInUp {
  from { opacity: 0; transform: translateY(12px); }
  to   { opacity: 1; transform: translateY(0); }
}

@keyframes pulseGlow {
  0%, 100% { opacity: 0.5; }
  50%       { opacity: 1; }
}

@keyframes scanline {
  0%   { transform: translateY(-100%); }
  100% { transform: translateY(100vh); }
}

.fade-in-up {
  animation: fadeInUp 0.4s cubic-bezier(0.4,0,0.2,1) both;
}

/* ═══════════════════════════════════════════
   METRIC CARDS via st.metric()
═══════════════════════════════════════════ */
[data-testid="metric-container"] {
  background: var(--bg-surface) !important;
  border: 1px solid var(--border-default) !important;
  border-radius: var(--radius-lg) !important;
  padding: 18px 20px !important;
  transition: all var(--transition-normal) !important;
}

[data-testid="metric-container"]:hover {
  border-color: var(--border-strong) !important;
  box-shadow: 0 4px 20px rgba(0,0,0,0.3) !important;
  transform: translateY(-2px) !important;
}

[data-testid="stMetricLabel"] {
  color: var(--text-muted) !important;
  font-size: 11px !important;
  font-weight: 600 !important;
  text-transform: uppercase !important;
  letter-spacing: 0.06em !important;
}

[data-testid="stMetricValue"] {
  color: var(--text-primary) !important;
  font-size: 26px !important;
  font-weight: 700 !important;
  font-family: var(--font-mono) !important;
  letter-spacing: -0.02em !important;
}

[data-testid="stMetricDelta"] {
  font-size: 12px !important;
  font-weight: 500 !important;
}

/* Esconde navegação automática de páginas */
[data-testid="stSidebarNav"] {
    display: none !important;
}

[data-testid="stSidebarNavSeparator"] {
    display: none !important;
}
</style>
"""



def inject_design_system():
    """Injeta o sistema de design completo no Streamlit."""
    import streamlit as st
    st.markdown(DESIGN_SYSTEM_CSS, unsafe_allow_html=True)