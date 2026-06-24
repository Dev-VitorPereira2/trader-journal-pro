import streamlit as st
from database.connection import get_db_session
from services.estrategia_service import EstrategiaService
from services.emocao_service import EmocaoService
from dto.estrategia_dto import EstrategiaCreateDTO
from dto.emocao_dto import EmocaoCreateDTO
from pages.components import section_header
from config.settings import settings
from config.logging_config import logger


def render():
    st.title("⚙️ Configurações")

    tab1, tab2, tab3 = st.tabs(["🎯 Estratégias", "😊 Emoções", "ℹ️ Sistema"])

    # ── Estratégias ── #
    with tab1:
        section_header("Gerenciar Estratégias")

        with get_db_session() as session:
            est_service = EstrategiaService(session)
            estrategias = est_service.listar()

        st.markdown(f"**{len(estrategias)}** estratégias cadastradas.")
        for est in estrategias:
            col1, col2, col3 = st.columns([3, 5, 1])
            with col1:
                st.markdown(f"**{est.nome}**")
            with col2:
                st.markdown(est.descricao or "—")
            with col3:
                if st.button("🗑️", key=f"del_est_{est.id}", help=f"Excluir {est.nome}"):
                    with get_db_session() as s2:
                        EstrategiaService(s2).deletar(est.id)
                    st.success(f"Estratégia **{est.nome}** excluída.")
                    st.rerun()

        st.divider()
        section_header("Adicionar Nova Estratégia")
        with st.form("form_nova_estrategia"):
            nome_est = st.text_input("Nome da Estratégia", placeholder="Ex: VWAP Reversal")
            desc_est = st.text_area("Descrição", placeholder="Descreva como a estratégia funciona...")
            if st.form_submit_button("➕ Adicionar", type="primary"):
                if nome_est.strip():
                    with get_db_session() as s3:
                        EstrategiaService(s3).criar(EstrategiaCreateDTO(nome=nome_est.strip(), descricao=desc_est.strip() or None))
                    st.success(f"Estratégia **{nome_est}** adicionada!")
                    st.rerun()
                else:
                    st.error("Nome é obrigatório.")

    # ── Emoções ── #
    with tab2:
        section_header("Gerenciar Emoções")

        with get_db_session() as session:
            emocao_service = EmocaoService(session)
            emocoes = emocao_service.listar()

        st.markdown(f"**{len(emocoes)}** emoções cadastradas.")
        for em in emocoes:
            col1, col2 = st.columns([9, 1])
            with col1:
                st.markdown(f"• {em.nome}")
            with col2:
                if st.button("🗑️", key=f"del_em_{em.id}", help=f"Excluir {em.nome}"):
                    with get_db_session() as s4:
                        EmocaoService(s4)._repo.delete(EmocaoService(s4)._repo.get_by_id(em.id))
                    st.success(f"Emoção **{em.nome}** excluída.")
                    st.rerun()

        st.divider()
        section_header("Adicionar Nova Emoção")
        with st.form("form_nova_emocao"):
            nome_em = st.text_input("Nome da Emoção", placeholder="Ex: Determinado")
            if st.form_submit_button("➕ Adicionar", type="primary"):
                if nome_em.strip():
                    with get_db_session() as s5:
                        EmocaoService(s5).criar(EmocaoCreateDTO(nome=nome_em.strip()))
                    st.success(f"Emoção **{nome_em}** adicionada!")
                    st.rerun()
                else:
                    st.error("Nome é obrigatório.")

    # ── Sistema ── #
    with tab3:
        section_header("Informações do Sistema")

        col1, col2 = st.columns(2)
        with col1:
            st.markdown("**Banco de Dados**")
            st.code(f"Host: {settings.DB_HOST}\nPorta: {settings.DB_PORT}\nBanco: {settings.DB_NAME}", language="text")
        with col2:
            st.markdown("**Ambiente**")
            st.code(f"Env: {settings.APP_ENV}\nLog Level: {settings.LOG_LEVEL}\nUpload Dir: {settings.UPLOAD_DIR}", language="text")

        st.divider()
        st.markdown("**Sobre o Trader Journal Pro**")
        st.markdown(
            """
            - **Versão:** 1.0.0
            - **Stack:** Python 3.13 · SQLAlchemy 2.x · MySQL 8 · Streamlit · Plotly · Pandas · Pydantic
            - **Arquitetura:** Clean Architecture · Repository Pattern · Service Layer · DTO Pattern
            - **Preparado para:** FastAPI · IA (OpenAI / Claude / Gemini) · CSV/Excel Import · Integração com corretoras
            """
        )

        if st.button("🔄 Testar conexão com banco", type="secondary"):
            try:
                with get_db_session() as session:
                    session.execute(__import__("sqlalchemy").text("SELECT 1"))
                st.success("✅ Conexão com o banco de dados OK!")
            except Exception as e:
                st.error(f"❌ Falha na conexão: {e}")
