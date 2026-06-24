"""
Componentes reutilizáveis para o Streamlit Dashboard.
"""
import streamlit as st
import plotly.graph_objects as go
import plotly.express as px
import pandas as pd
from typing import Any, Dict, List, Optional

# ------------------------------------------------------------------ #
#  Paleta de cores                                                      #
# ------------------------------------------------------------------ #
COLORS = {
    "verde": "#00C896",
    "vermelho": "#FF4D6D",
    "azul": "#3A86FF",
    "amarelo": "#FFD60A",
    "cinza": "#8B8D97",
    "fundo": "#0E1117",
    "card": "#1A1D27",
    "texto": "#FAFAFA",
}


def kpi_card(label: str, value: Any, delta: Optional[str] = None, prefix: str = "", suffix: str = "", color: Optional[str] = None) -> None:
    """Renderiza um card de KPI com estilo customizado."""
    if color is None:
        if isinstance(value, (int, float)):
            color = COLORS["verde"] if value >= 0 else COLORS["vermelho"]
        else:
            color = COLORS["azul"]

    formatted = f"{prefix}{value:,.2f}{suffix}" if isinstance(value, float) else f"{prefix}{value}{suffix}"

    st.markdown(
        f"""
        <div style="
            background: {COLORS['card']};
            border-radius: 12px;
            padding: 18px 20px;
            border-left: 4px solid {color};
            margin-bottom: 8px;
        ">
            <p style="color: {COLORS['cinza']}; font-size: 13px; margin: 0 0 4px 0; font-weight: 500;">{label}</p>
            <p style="color: {color}; font-size: 24px; font-weight: 700; margin: 0;">{formatted}</p>
            {"" if not delta else f'<p style="color:{COLORS["cinza"]}; font-size:12px; margin:4px 0 0 0;">{delta}</p>'}
        </div>
        """,
        unsafe_allow_html=True,
    )


def section_header(title: str, subtitle: str = "") -> None:
    st.markdown(
        f"""
        <div style="margin: 32px 0 16px 0;">
            <h2 style="color: {COLORS['texto']}; margin: 0; font-size: 22px; font-weight: 700;">{title}</h2>
            {"" if not subtitle else f'<p style="color:{COLORS["cinza"]}; font-size:14px; margin: 4px 0 0 0;">{subtitle}</p>'}
        </div>
        """,
        unsafe_allow_html=True,
    )


def resultado_badge(valor: float) -> str:
    if valor > 0:
        return f"🟢 R$ {valor:,.2f}"
    elif valor < 0:
        return f"🔴 R$ {valor:,.2f}"
    return f"⚪ R$ {valor:,.2f}"


# ------------------------------------------------------------------ #
#  Gráficos                                                             #
# ------------------------------------------------------------------ #

def chart_curva_capital(df: pd.DataFrame) -> go.Figure:
    fig = go.Figure()
    fig.add_trace(
        go.Scatter(
            x=df["data"],
            y=df["resultado_acumulado"],
            mode="lines+markers",
            name="Capital",
            line=dict(color=COLORS["azul"], width=2),
            fill="tozeroy",
            fillcolor="rgba(58,134,255,0.08)",
            marker=dict(size=4),
        )
    )
    fig.add_hline(y=0, line_dash="dash", line_color=COLORS["cinza"], opacity=0.5)
    fig.update_layout(**_base_layout("Curva de Capital Acumulado", "Data", "R$"))
    return fig


def chart_resultado_diario(df: pd.DataFrame) -> go.Figure:
    colors = [COLORS["verde"] if v >= 0 else COLORS["vermelho"] for v in df["resultado"]]
    fig = go.Figure(
        go.Bar(
            x=df["data"],
            y=df["resultado"],
            marker_color=colors,
            name="Resultado Diário",
        )
    )
    fig.add_hline(y=0, line_dash="dash", line_color=COLORS["cinza"], opacity=0.5)
    fig.update_layout(**_base_layout("Resultado por Dia", "Data", "R$"))
    return fig


def chart_resultado_mensal(df: pd.DataFrame) -> go.Figure:
    colors = [COLORS["verde"] if v >= 0 else COLORS["vermelho"] for v in df["resultado"]]
    fig = go.Figure(
        go.Bar(
            x=df["mes"],
            y=df["resultado"],
            marker_color=colors,
            text=[f"R$ {v:,.0f}" for v in df["resultado"]],
            textposition="outside",
        )
    )
    fig.update_layout(**_base_layout("Resultado Mensal", "Mês", "R$"))
    return fig


def chart_resultado_semanal(df: pd.DataFrame) -> go.Figure:
    colors = [COLORS["verde"] if v >= 0 else COLORS["vermelho"] for v in df["resultado"]]
    fig = go.Figure(
        go.Bar(
            x=df["semana"],
            y=df["resultado"],
            marker_color=colors,
        )
    )
    fig.update_layout(**_base_layout("Resultado Semanal", "Semana", "R$"))
    return fig


def chart_por_estrategia(df: pd.DataFrame) -> go.Figure:
    df_sorted = df.sort_values("resultado_total")
    colors = [COLORS["verde"] if v >= 0 else COLORS["vermelho"] for v in df_sorted["resultado_total"]]
    fig = go.Figure(
        go.Bar(
            x=df_sorted["resultado_total"],
            y=df_sorted["estrategia"],
            orientation="h",
            marker_color=colors,
            text=[f"R$ {v:,.0f}" for v in df_sorted["resultado_total"]],
            textposition="outside",
        )
    )
    fig.update_layout(**_base_layout("Resultado por Estratégia", "R$", "Estratégia"))
    return fig


def chart_por_ativo(df: pd.DataFrame) -> go.Figure:
    df_sorted = df.sort_values("resultado_total", ascending=False)
    colors = [COLORS["verde"] if v >= 0 else COLORS["vermelho"] for v in df_sorted["resultado_total"]]
    fig = go.Figure(
        go.Bar(
            x=df_sorted["ativo"],
            y=df_sorted["resultado_total"],
            marker_color=colors,
            text=[f"R$ {v:,.0f}" for v in df_sorted["resultado_total"]],
            textposition="outside",
        )
    )
    fig.update_layout(**_base_layout("Resultado por Ativo", "Ativo", "R$"))
    return fig


def chart_por_horario(df: pd.DataFrame) -> go.Figure:
    fig = go.Figure(
        go.Bar(
            x=df["hora"].astype(str) + "h",
            y=df["resultado_total"],
            marker_color=[COLORS["verde"] if v >= 0 else COLORS["vermelho"] for v in df["resultado_total"]],
        )
    )
    fig.update_layout(**_base_layout("Resultado por Horário de Entrada", "Hora", "R$"))
    return fig


def chart_por_dia_semana(df: pd.DataFrame) -> go.Figure:
    traducoes = {
        "Monday": "Segunda", "Tuesday": "Terça", "Wednesday": "Quarta",
        "Thursday": "Quinta", "Friday": "Sexta", "Saturday": "Sábado", "Sunday": "Domingo",
    }
    df = df.copy()
    df["dia_semana"] = df["dia_semana"].map(traducoes)
    fig = go.Figure(
        go.Bar(
            x=df["dia_semana"],
            y=df["resultado_total"],
            marker_color=[COLORS["verde"] if v >= 0 else COLORS["vermelho"] for v in df["resultado_total"]],
            text=[f"R$ {v:,.0f}" for v in df["resultado_total"]],
            textposition="outside",
        )
    )
    fig.update_layout(**_base_layout("Resultado por Dia da Semana", "Dia", "R$"))
    return fig


def chart_distribuicao(df: pd.DataFrame) -> go.Figure:
    ganhos = df[df["resultado_reais"] > 0]["resultado_reais"]
    perdas = df[df["resultado_reais"] < 0]["resultado_reais"]

    fig = go.Figure()
    fig.add_trace(go.Histogram(x=ganhos, name="Ganhos", marker_color=COLORS["verde"], opacity=0.75))
    fig.add_trace(go.Histogram(x=perdas, name="Perdas", marker_color=COLORS["vermelho"], opacity=0.75))
    fig.update_layout(barmode="overlay", **_base_layout("Distribuição de Ganhos e Perdas", "R$", "Frequência"))
    return fig


def chart_emocoes(df: pd.DataFrame) -> go.Figure:
    fig = px.bar(
        df,
        x="emocao",
        y="resultado_total",
        color="resultado_total",
        color_continuous_scale=[[0, COLORS["vermelho"]], [0.5, COLORS["cinza"]], [1, COLORS["verde"]]],
        text=df["resultado_total"].apply(lambda v: f"R$ {v:,.0f}"),
        title="Resultado por Emoção",
    )
    fig.update_traces(textposition="outside")
    fig.update_layout(**_base_layout("Resultado por Emoção", "Emoção", "R$"))
    return fig


def chart_taxa_acerto_emocao(df: pd.DataFrame) -> go.Figure:
    fig = go.Figure(
        go.Bar(
            x=df["emocao"],
            y=df["taxa_acerto"],
            marker_color=COLORS["azul"],
            text=[f"{v:.1f}%" for v in df["taxa_acerto"]],
            textposition="outside",
        )
    )
    fig.add_hline(y=50, line_dash="dash", line_color=COLORS["amarelo"], annotation_text="50%")
    fig.update_layout(**_base_layout("Taxa de Acerto por Emoção", "Emoção", "%"))
    return fig


# ------------------------------------------------------------------ #
#  Layout helper                                                        #
# ------------------------------------------------------------------ #

def _base_layout(title: str, xaxis_title: str = "", yaxis_title: str = "") -> dict:
    return dict(
        title=dict(text=title, font=dict(color=COLORS["texto"], size=16)),
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font=dict(color=COLORS["texto"]),
        xaxis=dict(
            title=xaxis_title,
            gridcolor="rgba(255,255,255,0.05)",
            showline=False,
        ),
        yaxis=dict(
            title=yaxis_title,
            gridcolor="rgba(255,255,255,0.05)",
            showline=False,
        ),
        margin=dict(l=20, r=20, t=50, b=20),
        height=380,
        showlegend=True,
        legend=dict(bgcolor="rgba(0,0,0,0)"),
    )
