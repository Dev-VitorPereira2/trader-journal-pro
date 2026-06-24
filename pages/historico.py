import streamlit as st
import pandas as pd
from datetime import datetime, date
from database.connection import get_db_session
from services.operacao_service import OperacaoService
from services.estrategia_service import EstrategiaService
from services.emocao_service import EmocaoService
from services.upload_service import UploadService
from dto.operacao_dto import OperacaoFilterDTO, OperacaoUpdateDTO
from pages.components import section_header, resultado_badge, COLORS
from config.logging_config import logger
from pathlib import Path


def render():
    st.title("📂 Histórico de Operações")

    with get_db_session() as session:
        op_service = OperacaoService(session)
        est_service = EstrategiaService(session)
        emocao_service = EmocaoService(session)

        estrategias = est_service.listar()
        emocoes = emocao_service.listar()
        est_map = {e.nome: e.id for e in estrategias}
        emocao_map = {e.nome: e.id for e in emocoes}

        # ── Filtros ── #
        section_header("🔍 Filtros")
        col1, col2, col3, col4, col5 = st.columns(5)
        with col1:
            data_inicio = st.date_input("De", value=None, key="hist_data_inicio")
        with col2:
            data_fim = st.date_input("Até", value=None, key="hist_data_fim")
        with col3:
            filtro_ativo = st.text_input("Ativo", placeholder="Ex: WINM25", key="hist_ativo")
        with col4:
            filtro_estrategia = st.selectbox(
                "Estratégia", ["Todas"] + [e.nome for e in estrategias], key="hist_estrategia"
            )
        with col5:
            filtro_resultado = st.selectbox(
                "Resultado", ["Todos", "ganho", "perda", "neutro"], key="hist_resultado"
            )

        col6, _ = st.columns([2, 8])
        with col6:
            filtro_emocao = st.selectbox(
                "Emoção", ["Todas"] + [e.nome for e in emocoes], key="hist_emocao"
            )

        filtros = OperacaoFilterDTO(
            data_inicio=data_inicio,
            data_fim=data_fim,
            ativo=filtro_ativo.strip() if filtro_ativo.strip() else None,
            estrategia_id=est_map.get(filtro_estrategia) if filtro_estrategia != "Todas" else None,
            emocao_id=emocao_map.get(filtro_emocao) if filtro_emocao != "Todas" else None,
            tipo_resultado=filtro_resultado if filtro_resultado != "Todos" else None,
        )

        operacoes = op_service.filtrar(filtros)

        st.markdown(f"**{len(operacoes)}** operações encontradas.")

        if not operacoes:
            st.info("Nenhuma operação encontrada com os filtros aplicados.")
            return

        # ── Tabela ── #
        section_header("📋 Operações")

        rows = []
        for op in operacoes:
            rows.append({
                "ID": op.id,
                "Data": op.data_operacao.strftime("%d/%m/%Y"),
                "Ativo": op.ativo,
                "Tipo": op.tipo_operacao,
                "Estratégia": op.estrategia.nome if op.estrategia else "—",
                "Entrada": f"R$ {op.entrada:,.2f}" if op.entrada else "—",
                "Saída": f"R$ {op.saida:,.2f}" if op.saida else "—",
                "Resultado (R$)": op.resultado_reais or 0.0,
                "Pts/Pips": op.resultado_pontos or 0.0,
                "Contratos": op.quantidade_contratos,
                "Emoção": op.emocao.nome if op.emocao else "—",
                "Seguiu Plano": "✅" if op.seguiu_plano else "❌",
            })

        df = pd.DataFrame(rows)

        # Colorir resultados
        def color_resultado(val):
            if val > 0:
                return f"color: {COLORS['verde']}"
            elif val < 0:
                return f"color: {COLORS['vermelho']}"
            return ""

        styled_df = df.style.map(color_resultado, subset=["Resultado (R$)"])
        st.dataframe(styled_df, use_container_width=True, hide_index=True)

        # ── Detalhe / Editar / Excluir ── #
        section_header("🔎 Detalhar / Editar / Excluir")
        op_id = st.number_input("ID da operação", min_value=1, step=1, key="detail_id")

        col_view, col_edit, col_del = st.columns(3)

        with col_view:
            if st.button("👁️ Visualizar", use_container_width=True):
                _visualizar_operacao(op_id, session)

        with col_edit:
            if st.button("✏️ Editar", use_container_width=True):
                st.session_state["editando_id"] = op_id

        with col_del:
            if st.button("🗑️ Excluir", use_container_width=True, type="primary"):
                st.session_state["excluindo_id"] = op_id

    # Fora do context manager para abrir nova sessão
    if "excluindo_id" in st.session_state:
        _confirmar_exclusao(st.session_state["excluindo_id"])

    if "editando_id" in st.session_state:
        _form_edicao(st.session_state["editando_id"])


def _visualizar_operacao(op_id: int, session) -> None:
    from services.operacao_service import OperacaoService
    op_service = OperacaoService(session)
    op = op_service.buscar_por_id(op_id)
    if not op:
        st.error(f"Operação #{op_id} não encontrada.")
        return

    with st.expander(f"📄 Operação #{op.id} — {op.ativo} ({op.data_operacao})", expanded=True):
        col1, col2, col3 = st.columns(3)
        col1.metric("Ativo", op.ativo)
        col2.metric("Tipo", op.tipo_operacao)
        col3.metric("Resultado", resultado_badge(op.resultado_reais or 0))

        st.markdown(f"**Estratégia:** {op.estrategia.nome if op.estrategia else '—'}")
        st.markdown(f"**Emoção:** {op.emocao.nome if op.emocao else '—'}")
        st.markdown(f"**Entrada:** {op.entrada}  |  **Stop:** {op.stop_loss}  |  **Take:** {op.take_profit}  |  **Saída:** {op.saida}")
        st.markdown(f"**Contratos:** {op.quantidade_contratos}")
        if op.observacoes:
            st.markdown(f"**Observações:** {op.observacoes}")

        # Exibir imagens
        if op.uploads:
            st.markdown("**📸 Prints:**")
            img_cols = st.columns(min(len(op.uploads), 3))
            for idx, upload in enumerate(op.uploads):
                path = Path(upload.caminho_arquivo)
                if path.exists():
                    img_cols[idx % 3].image(str(path), caption=upload.tipo_imagem, use_column_width=True)


def _confirmar_exclusao(op_id: int) -> None:
    st.warning(f"⚠️ Tem certeza que deseja excluir a operação **#{op_id}**?")
    col1, col2 = st.columns(2)
    with col1:
        if st.button("✅ Confirmar exclusão", type="primary", key="confirm_del"):
            with get_db_session() as session:
                op_service = OperacaoService(session)
                success = op_service.deletar_operacao(op_id)
                if success:
                    st.success(f"Operação #{op_id} excluída.")
                    logger.info(f"Operação #{op_id} excluída via UI.")
                else:
                    st.error(f"Operação #{op_id} não encontrada.")
            del st.session_state["excluindo_id"]
            st.rerun()
    with col2:
        if st.button("❌ Cancelar", key="cancel_del"):
            del st.session_state["excluindo_id"]
            st.rerun()


def _form_edicao(op_id: int) -> None:
    with get_db_session() as session:
        op_service = OperacaoService(session)
        est_service = EstrategiaService(session)
        emocao_service = EmocaoService(session)

        op = op_service.buscar_por_id(op_id)
        if not op:
            st.error(f"Operação #{op_id} não encontrada.")
            del st.session_state["editando_id"]
            return

        estrategias = est_service.listar()
        emocoes = emocao_service.listar()
        est_map = {e.nome: e.id for e in estrategias}
        emocao_map = {e.nome: e.id for e in emocoes}
        est_nomes = list(est_map.keys())
        emocao_nomes = list(emocao_map.keys())

        section_header(f"✏️ Editando Operação #{op_id}")

        with st.form(f"form_edit_{op_id}"):
            col1, col2, col3 = st.columns(3)
            with col1:
                data_operacao = st.date_input("Data", value=op.data_operacao)
            with col2:
                ativo = st.text_input("Ativo", value=op.ativo)
            with col3:
                tipo_operacao = st.selectbox("Tipo", ["COMPRA", "VENDA"], index=0 if op.tipo_operacao == "COMPRA" else 1)

            col4, col5 = st.columns(2)
            with col4:
                est_idx = est_nomes.index(op.estrategia.nome) if op.estrategia and op.estrategia.nome in est_nomes else 0
                estrategia_nome = st.selectbox("Estratégia", est_nomes, index=est_idx)
            with col5:
                emocao_idx = emocao_nomes.index(op.emocao.nome) if op.emocao and op.emocao.nome in emocao_nomes else 0
                emocao_nome = st.selectbox("Emoção", emocao_nomes, index=emocao_idx)

            col6, col7, col8, col9 = st.columns(4)
            with col6:
                entrada = st.number_input("Entrada", format="%.2f", value=float(op.entrada or 0))
            with col7:
                stop_loss = st.number_input("Stop", format="%.2f", value=float(op.stop_loss or 0))
            with col8:
                take_profit = st.number_input("Take", format="%.2f", value=float(op.take_profit or 0))
            with col9:
                saida = st.number_input("Saída", format="%.2f", value=float(op.saida or 0))

            col10, col11, col12 = st.columns(3)
            with col10:
                resultado_reais = st.number_input("Resultado (R$)", format="%.2f", value=float(op.resultado_reais or 0))
            with col11:
                resultado_pontos = st.number_input("Pontos", format="%.2f", value=float(op.resultado_pontos or 0))
            with col12:
                quantidade_contratos = st.number_input("Contratos", min_value=1, value=int(op.quantidade_contratos or 1))

            col13, col14 = st.columns(2)
            with col13:
                seguiu_plano = st.checkbox("Seguiu plano", value=bool(op.seguiu_plano))
            with col14:
                operou_fora = st.checkbox("Operou fora do plano", value=bool(op.operou_fora_do_plano))

            observacoes = st.text_area("Observações", value=op.observacoes or "")

            col_save, col_cancel = st.columns(2)
            with col_save:
                save = st.form_submit_button("💾 Salvar alterações", type="primary", use_container_width=True)
            with col_cancel:
                cancel = st.form_submit_button("❌ Cancelar", use_container_width=True)

    if save:
        with get_db_session() as session2:
            op_service2 = OperacaoService(session2)
            est_service2 = EstrategiaService(session2)
            emocao_service2 = EmocaoService(session2)

            estrategias2 = est_service2.listar()
            emocoes2 = emocao_service2.listar()
            est_map2 = {e.nome: e.id for e in estrategias2}
            emocao_map2 = {e.nome: e.id for e in emocoes2}

            dto = OperacaoUpdateDTO(
                id=op_id,
                data_operacao=data_operacao,
                ativo=ativo.upper().strip(),
                tipo_operacao=tipo_operacao,
                estrategia_id=est_map2.get(estrategia_nome),
                emocao_id=emocao_map2.get(emocao_nome),
                entrada=entrada if entrada > 0 else None,
                stop_loss=stop_loss if stop_loss > 0 else None,
                take_profit=take_profit if take_profit > 0 else None,
                saida=saida if saida > 0 else None,
                resultado_reais=resultado_reais,
                resultado_pontos=resultado_pontos,
                quantidade_contratos=quantidade_contratos,
                seguiu_plano=seguiu_plano,
                operou_fora_do_plano=operou_fora,
                observacoes=observacoes.strip() if observacoes.strip() else None,
            )
            op_service2.atualizar_operacao(dto)

        st.success(f"Operação #{op_id} atualizada com sucesso!")
        del st.session_state["editando_id"]
        st.rerun()

    if cancel:
        del st.session_state["editando_id"]
        st.rerun()
