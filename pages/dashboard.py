import streamlit as st
from database.connection import get_db_session
from services.analytics_service import AnalyticsService
from pages.components import (
    kpi_card, section_header, resultado_badge,
    chart_curva_capital, chart_resultado_diario, chart_resultado_mensal,
    chart_por_estrategia, chart_por_ativo, chart_distribuicao,
)


def render():
    st.title("📊 Dashboard")
    st.markdown("Visão geral da sua performance como trader.")

    with get_db_session() as session:
        analytics = AnalyticsService(session)
        kpis = analytics.get_kpis()

        if kpis["total_operacoes"] == 0:
            st.info("Nenhuma operação registrada ainda. Vá em **Nova Operação** para começar.")
            return

        # ── KPIs ── #
        section_header("KPIs Gerais", f"Total de {kpis['total_operacoes']} operações registradas")

        col1, col2, col3, col4 = st.columns(4)
        with col1:
            kpi_card("Resultado Líquido", kpis["resultado_liquido"], prefix="R$ ")
        with col2:
            kpi_card("Taxa de Acerto", kpis["taxa_acerto"], suffix="%")
        with col3:
            kpi_card("Profit Factor", kpis["profit_factor"])
        with col4:
            kpi_card("Expectância", kpis["expectancia"], prefix="R$ ")

        col5, col6, col7, col8 = st.columns(4)
        with col5:
            kpi_card("Lucro Total", kpis["lucro_total"], prefix="R$ ")
        with col6:
            kpi_card("Prejuízo Total", -kpis["prejuizo_total"], prefix="R$ ")
        with col7:
            kpi_card("Melhor Op.", kpis["melhor_operacao"], prefix="R$ ", delta=kpis["melhor_ativo"])
        with col8:
            kpi_card("Pior Op.", kpis["pior_operacao"], prefix="R$ ", delta=kpis["pior_ativo"])

        col9, col10, col11, col12 = st.columns(4)
        with col9:
            kpi_card("Ops. Ganhadoras", kpis["operacoes_ganho"], suffix=" ops")
        with col10:
            kpi_card("Ops. Perdedoras", kpis["operacoes_perda"], suffix=" ops")
        with col11:
            kpi_card("Seq. Ganhos", kpis["sequencia_ganhos"], suffix=" seguidas")
        with col12:
            kpi_card("Seq. Perdas", kpis["sequencia_perdas"], suffix=" seguidas")

        # ── Insights ── #
        section_header("💡 Insights Automáticos")
        insights = analytics.get_insights()
        for insight in insights:
            st.markdown(f"- {insight}")

        # ── Gráficos ── #
        section_header("📈 Curva de Capital")
        curva_df = analytics.get_curva_capital()
        if not curva_df.empty:
            st.plotly_chart(chart_curva_capital(curva_df), use_container_width=True)

        col_a, col_b = st.columns(2)
        with col_a:
            section_header("📅 Resultado Diário")
            diario_df = analytics.get_resultado_diario()
            if not diario_df.empty:
                st.plotly_chart(chart_resultado_diario(diario_df), use_container_width=True)

        with col_b:
            section_header("📆 Resultado Mensal")
            mensal_df = analytics.get_resultado_mensal()
            if not mensal_df.empty:
                st.plotly_chart(chart_resultado_mensal(mensal_df), use_container_width=True)

        col_c, col_d = st.columns(2)
        with col_c:
            section_header("🎯 Por Estratégia")
            est_df = analytics.get_resultado_por_estrategia()
            if not est_df.empty:
                st.plotly_chart(chart_por_estrategia(est_df), use_container_width=True)

        with col_d:
            section_header("📌 Por Ativo")
            ativo_df = analytics.get_resultado_por_ativo()
            if not ativo_df.empty:
                st.plotly_chart(chart_por_ativo(ativo_df), use_container_width=True)

        section_header("📊 Distribuição de Resultados")
        dist_df = analytics.get_distribuicao_resultados()
        if not dist_df.empty:
            st.plotly_chart(chart_distribuicao(dist_df), use_container_width=True)
