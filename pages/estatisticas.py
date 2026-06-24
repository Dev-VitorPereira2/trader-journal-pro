import streamlit as st
from database.connection import get_db_session
from services.analytics_service import AnalyticsService
from pages.components import (
    section_header,
    chart_resultado_semanal,
    chart_por_horario,
    chart_por_dia_semana,
    chart_por_estrategia,
    chart_por_ativo,
    chart_distribuicao,
    COLORS,
)


def render():
    st.title("📈 Estatísticas Avançadas")
    st.markdown("Análise profunda da sua performance.")

    with get_db_session() as session:
        analytics = AnalyticsService(session)
        kpis = analytics.get_kpis()

        if kpis["total_operacoes"] == 0:
            st.info("Nenhuma operação registrada ainda.")
            return

        # ── Resumo geral ── #
        section_header("📊 Resumo Geral")

        col1, col2, col3 = st.columns(3)
        with col1:
            st.metric("Total de Operações", kpis["total_operacoes"])
            st.metric("Taxa de Acerto", f"{kpis['taxa_acerto']}%")
        with col2:
            st.metric("Profit Factor", kpis["profit_factor"])
            st.metric("Expectância Matemática", f"R$ {kpis['expectancia']:,.2f}")
        with col3:
            st.metric("Média de Ganho", f"R$ {kpis['media_ganho']:,.2f}")
            st.metric("Média de Perda", f"R$ {kpis['media_perda']:,.2f}")

        # ── Por Estratégia ── #
        section_header("🎯 Por Estratégia")
        est_df = analytics.get_resultado_por_estrategia()
        if not est_df.empty:
            col_a, col_b = st.columns([2, 1])
            with col_a:
                st.plotly_chart(chart_por_estrategia(est_df), use_container_width=True)
            with col_b:
                st.dataframe(
                    est_df.rename(columns={
                        "estrategia": "Estratégia",
                        "resultado_total": "Resultado (R$)",
                        "total_ops": "Ops",
                        "media": "Média (R$)",
                    }).style.format({
                        "Resultado (R$)": "R$ {:,.2f}",
                        "Média (R$)": "R$ {:,.2f}",
                    }),
                    use_container_width=True,
                    hide_index=True,
                )

        # ── Por Ativo ── #
        section_header("📌 Por Ativo")
        ativo_df = analytics.get_resultado_por_ativo()
        if not ativo_df.empty:
            col_c, col_d = st.columns([2, 1])
            with col_c:
                st.plotly_chart(chart_por_ativo(ativo_df), use_container_width=True)
            with col_d:
                st.dataframe(
                    ativo_df.rename(columns={
                        "ativo": "Ativo",
                        "resultado_total": "Resultado (R$)",
                        "total_ops": "Ops",
                        "media": "Média (R$)",
                    }).style.format({
                        "Resultado (R$)": "R$ {:,.2f}",
                        "Média (R$)": "R$ {:,.2f}",
                    }),
                    use_container_width=True,
                    hide_index=True,
                )

        # ── Por Horário ── #
        section_header("⏰ Por Horário de Entrada")
        horario_df = analytics.get_resultado_por_horario()
        if not horario_df.empty:
            st.plotly_chart(chart_por_horario(horario_df), use_container_width=True)
            melhor_hora = horario_df.loc[horario_df["resultado_total"].idxmax()]
            st.info(
                f"🏆 Melhor horário: **{int(melhor_hora['hora'])}h** "
                f"— R$ {melhor_hora['resultado_total']:,.2f} "
                f"em {int(melhor_hora['total_ops'])} operações"
            )
        else:
            st.info("Sem dados de horário registrados.")

        # ── Por Dia da Semana ── #
        section_header("📅 Por Dia da Semana")
        dia_df = analytics.get_resultado_por_dia_semana()
        if not dia_df.empty:
            st.plotly_chart(chart_por_dia_semana(dia_df), use_container_width=True)

        # ── Semanal ── #
        section_header("📆 Resultado Semanal")
        semanal_df = analytics.get_resultado_semanal()
        if not semanal_df.empty:
            st.plotly_chart(chart_resultado_semanal(semanal_df), use_container_width=True)

        # ── Distribuição ── #
        section_header("📊 Distribuição de Resultados")
        dist_df = analytics.get_distribuicao_resultados()
        if not dist_df.empty:
            st.plotly_chart(chart_distribuicao(dist_df), use_container_width=True)

        # ── Plano ── #
        section_header("📋 Disciplina — Seguiu o Plano?")
        import pandas as pd
        from database.connection import get_db_session as gds
        with gds() as s2:
            from repositories.operacao_repository import OperacaoRepository
            repo = OperacaoRepository(s2)
            ops = repo.get_all_with_relations()
            if ops:
                plano_data = [
                    {
                        "seguiu_plano": "Sim" if op.seguiu_plano else "Não",
                        "resultado": op.resultado_reais or 0,
                    }
                    for op in ops
                ]
                df_plano = pd.DataFrame(plano_data)
                resumo_plano = (
                    df_plano.groupby("seguiu_plano")["resultado"]
                    .agg(["sum", "count", "mean"])
                    .reset_index()
                    .rename(columns={"seguiu_plano": "Seguiu Plano", "sum": "Total (R$)", "count": "Ops", "mean": "Média (R$)"})
                )
                col_e, col_f = st.columns(2)
                with col_e:
                    st.dataframe(
                        resumo_plano.style.format({"Total (R$)": "R$ {:,.2f}", "Média (R$)": "R$ {:,.2f}"}),
                        use_container_width=True,
                        hide_index=True,
                    )
                with col_f:
                    import plotly.express as px
                    fig = px.pie(resumo_plano, values="Ops", names="Seguiu Plano",
                                 color_discrete_map={"Sim": COLORS["verde"], "Não": COLORS["vermelho"]},
                                 title="Distribuição — Seguiu o Plano")
                    fig.update_layout(paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
                                      font_color=COLORS["texto"])
                    st.plotly_chart(fig, use_container_width=True)
