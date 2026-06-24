import streamlit as st
import plotly.express as px
import pandas as pd
from database.connection import get_db_session
from services.analytics_service import AnalyticsService
from pages.components import (
    section_header,
    chart_emocoes,
    chart_taxa_acerto_emocao,
    COLORS,
)


def render():
    st.title("🧠 Psicologia do Trader")
    st.markdown(
        "Entenda como suas emoções impactam diretamente o seu resultado. "
        "Autoconhecimento é o ativo mais valioso de um trader."
    )

    with get_db_session() as session:
        analytics = AnalyticsService(session)
        emocao_df = analytics.get_analise_emocoes()

        if emocao_df.empty:
            st.info("Nenhuma operação com emoção registrada ainda.")
            return

        # ── Insights ── #
        section_header("💡 Insights Psicológicos")

        melhor_emocao = emocao_df.loc[emocao_df["resultado_total"].idxmax()]
        pior_emocao = emocao_df.loc[emocao_df["resultado_total"].idxmin()]
        melhor_taxa = emocao_df.loc[emocao_df["taxa_acerto"].idxmax()]

        col1, col2, col3 = st.columns(3)
        with col1:
            st.success(
                f"✅ **Emoção mais lucrativa**\n\n"
                f"**{melhor_emocao['emocao']}**\n\n"
                f"R$ {melhor_emocao['resultado_total']:,.2f} | "
                f"{melhor_emocao['taxa_acerto']:.1f}% acerto"
            )
        with col2:
            st.error(
                f"❌ **Emoção mais prejudicial**\n\n"
                f"**{pior_emocao['emocao']}**\n\n"
                f"R$ {pior_emocao['resultado_total']:,.2f} | "
                f"{pior_emocao['taxa_acerto']:.1f}% acerto"
            )
        with col3:
            st.info(
                f"🎯 **Maior taxa de acerto**\n\n"
                f"**{melhor_taxa['emocao']}**\n\n"
                f"{melhor_taxa['taxa_acerto']:.1f}% | "
                f"{int(melhor_taxa['total_ops'])} operações"
            )

        # ── Tabela Completa ── #
        section_header("📋 Resultado por Emoção")
        display_df = emocao_df.rename(columns={
            "emocao": "Emoção",
            "resultado_total": "Resultado Total (R$)",
            "total_ops": "Total Ops",
            "media": "Média (R$)",
            "ganhos": "Ops Ganhadoras",
            "taxa_acerto": "Taxa de Acerto (%)",
        })

        def color_resultado(val):
            if isinstance(val, float):
                if val > 0:
                    return f"color: {COLORS['verde']}"
                elif val < 0:
                    return f"color: {COLORS['vermelho']}"
            return ""

        styled = display_df.style.map(
            color_resultado, subset=["Resultado Total (R$)", "Média (R$)"]
        ).format({
            "Resultado Total (R$)": "R$ {:,.2f}",
            "Média (R$)": "R$ {:,.2f}",
            "Taxa de Acerto (%)": "{:.1f}%",
        })
        st.dataframe(styled, use_container_width=True, hide_index=True)

        # ── Gráficos ── #
        section_header("📊 Resultado Total por Emoção")
        st.plotly_chart(chart_emocoes(emocao_df), use_container_width=True)

        section_header("🎯 Taxa de Acerto por Emoção")
        st.plotly_chart(chart_taxa_acerto_emocao(emocao_df), use_container_width=True)

        # ── Média por emoção ── #
        section_header("💰 Ganho Médio por Emoção")
        fig_media = px.bar(
            emocao_df,
            x="emocao",
            y="media",
            color="media",
            color_continuous_scale=[[0, COLORS["vermelho"]], [0.5, COLORS["cinza"]], [1, COLORS["verde"]]],
            text=emocao_df["media"].apply(lambda v: f"R$ {v:,.2f}"),
            title="Ganho Médio por Emoção",
        )
        fig_media.update_traces(textposition="outside")
        fig_media.update_layout(
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)",
            font_color=COLORS["texto"],
            xaxis_title="Emoção",
            yaxis_title="R$",
            height=380,
        )
        st.plotly_chart(fig_media, use_container_width=True)

        # ── Análise de padrões ── #
        section_header("🔍 Análise de Padrões")

        col_a, col_b = st.columns(2)
        with col_a:
            st.markdown("**📌 Emoções com mais de 50% de acerto:**")
            alta_taxa = emocao_df[emocao_df["taxa_acerto"] >= 50]
            if not alta_taxa.empty:
                for _, row in alta_taxa.iterrows():
                    st.markdown(f"- **{row['emocao']}**: {row['taxa_acerto']:.1f}% — R$ {row['resultado_total']:,.2f}")
            else:
                st.info("Nenhuma emoção com taxa acima de 50%.")

        with col_b:
            st.markdown("**⚠️ Emoções com resultado negativo:**")
            negativas = emocao_df[emocao_df["resultado_total"] < 0]
            if not negativas.empty:
                for _, row in negativas.iterrows():
                    st.markdown(f"- **{row['emocao']}**: R$ {row['resultado_total']:,.2f} em {int(row['total_ops'])} ops")
            else:
                st.success("Nenhuma emoção gerando prejuízo acumulado. Parabéns!")

        # ── Dicas psicológicas ── #
        section_header("📚 Dicas de Psicologia do Trading")
        with st.expander("Ver dicas baseadas nos seus dados"):
            if pior_emocao["resultado_total"] < -500:
                st.warning(
                    f"⚠️ A emoção **{pior_emocao['emocao']}** está causando prejuízos significativos. "
                    "Considere implementar uma regra: ao se sentir assim, reduza o tamanho da posição ou não opere."
                )
            if melhor_emocao["taxa_acerto"] > 60:
                st.success(
                    f"✅ Quando você está **{melhor_emocao['emocao'].lower()}**, sua taxa de acerto sobe para "
                    f"{melhor_emocao['taxa_acerto']:.1f}%. Identifique o que gera esse estado e replique."
                )
            st.info(
                "📖 **Princípio fundamental:** Registrar suas emoções é o primeiro passo para controlá-las. "
                "Traders profissionais tratam a psicologia com a mesma seriedade que análise técnica."
            )
