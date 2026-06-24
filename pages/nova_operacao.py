import streamlit as st
from datetime import date, datetime
from database.connection import get_db_session
from services.operacao_service import OperacaoService
from services.estrategia_service import EstrategiaService
from services.emocao_service import EmocaoService
from services.upload_service import UploadService
from dto.operacao_dto import OperacaoCreateDTO
from pages.components import section_header, COLORS
from config.logging_config import logger


def render():
    st.title("➕ Nova Operação")
    st.markdown("Registre uma nova operação no seu diário de trading.")

    with get_db_session() as session:
        est_service = EstrategiaService(session)
        emocao_service = EmocaoService(session)

        estrategias = est_service.listar()
        emocoes = emocao_service.listar()

        est_map = {e.nome: e.id for e in estrategias}
        emocao_map = {e.nome: e.id for e in emocoes}

        with st.form("form_nova_operacao", clear_on_submit=True):
            section_header("📋 Dados da Operação")

            col1, col2, col3 = st.columns(3)
            with col1:
                data_operacao = st.date_input("📅 Data", value=date.today())
            with col2:
                ativo = st.text_input("📌 Ativo", placeholder="Ex: WINM25, WDOK25, PETR4")
            with col3:
                tipo_operacao = st.selectbox("↕️ Tipo", ["COMPRA", "VENDA"])

            col4, col5 = st.columns(2)
            with col4:
                estrategia_nome = st.selectbox(
                    "🎯 Estratégia",
                    options=["— Selecione —"] + list(est_map.keys()),
                )
            with col5:
                quantidade_contratos = st.number_input("📦 Contratos / Lotes", min_value=1, value=1)

            section_header("💰 Preços")

            col6, col7, col8, col9 = st.columns(4)
            with col6:
                entrada = st.number_input("Entrada", min_value=0.0, format="%.2f", value=0.0)
            with col7:
                stop_loss = st.number_input("Stop Loss", min_value=0.0, format="%.2f", value=0.0)
            with col8:
                take_profit = st.number_input("Take Profit", min_value=0.0, format="%.2f", value=0.0)
            with col9:
                saida = st.number_input("Saída", min_value=0.0, format="%.2f", value=0.0)

            section_header("📊 Resultado")

            col10, col11 = st.columns(2)
            with col10:
                resultado_reais = st.number_input("Resultado (R$)", format="%.2f", value=0.0)
            with col11:
                resultado_pontos = st.number_input("Resultado (Pontos/Pips)", format="%.2f", value=0.0)

            section_header("⏰ Horários")

            col12, col13 = st.columns(2)
            with col12:
                horario_entrada_str = st.text_input("Horário Entrada", placeholder="Ex: 09:15", value="")
            with col13:
                horario_saida_str = st.text_input("Horário Saída", placeholder="Ex: 10:30", value="")

            section_header("🧠 Psicologia")

            col14, col15, col16 = st.columns(3)
            with col14:
                emocao_nome = st.selectbox(
                    "😊 Emoção ao operar",
                    options=["— Selecione —"] + list(emocao_map.keys()),
                )
            with col15:
                seguiu_plano = st.checkbox("✅ Seguiu o plano", value=True)
            with col16:
                operou_fora_do_plano = st.checkbox("⚠️ Operou fora do plano", value=False)

            observacoes = st.text_area("📝 Observações", placeholder="Descreva o setup, contexto de mercado, aprendizados...", height=120)

            section_header("📸 Prints / Screenshots")
            uploaded_files = st.file_uploader(
                "Faça upload de prints do setup (entrada, saída, contexto)",
                type=["jpg", "jpeg", "png", "gif", "webp"],
                accept_multiple_files=True,
            )
            tipo_imagem = st.selectbox("Tipo da imagem", ["setup", "entrada", "saida", "outro"])

            st.divider()
            submitted = st.form_submit_button("💾 Salvar Operação", use_container_width=True, type="primary")

        if submitted:
            # Validações básicas
            if not ativo.strip():
                st.error("O campo **Ativo** é obrigatório.")
                return

            # Parse horários
            horario_entrada = None
            horario_saida = None
            try:
                if horario_entrada_str.strip():
                    horario_entrada = datetime.strptime(horario_entrada_str.strip(), "%H:%M").time()
                if horario_saida_str.strip():
                    horario_saida = datetime.strptime(horario_saida_str.strip(), "%H:%M").time()
            except ValueError:
                st.error("Formato de horário inválido. Use HH:MM (ex: 09:15).")
                return

            estrategia_id = est_map.get(estrategia_nome)
            emocao_id = emocao_map.get(emocao_nome)

            try:
                dto = OperacaoCreateDTO(
                    data_operacao=data_operacao,
                    ativo=ativo.strip().upper(),
                    tipo_operacao=tipo_operacao,
                    estrategia_id=estrategia_id,
                    emocao_id=emocao_id,
                    entrada=entrada if entrada > 0 else None,
                    stop_loss=stop_loss if stop_loss > 0 else None,
                    take_profit=take_profit if take_profit > 0 else None,
                    saida=saida if saida > 0 else None,
                    resultado_reais=resultado_reais,
                    resultado_pontos=resultado_pontos if resultado_pontos != 0 else None,
                    horario_entrada=horario_entrada,
                    horario_saida=horario_saida,
                    quantidade_contratos=quantidade_contratos,
                    observacoes=observacoes.strip() if observacoes.strip() else None,
                    seguiu_plano=seguiu_plano,
                    operou_fora_do_plano=operou_fora_do_plano,
                )
            except Exception as e:
                st.error(f"Erro de validação: {e}")
                return

            with get_db_session() as session2:
                op_service = OperacaoService(session2)
                operacao = op_service.criar_operacao(dto)

                # Salvar uploads
                if uploaded_files:
                    upload_service = UploadService(session2)
                    for f in uploaded_files:
                        try:
                            upload_service.salvar_imagem(
                                operacao_id=operacao.id,
                                file_bytes=f.read(),
                                original_filename=f.name,
                                tipo_imagem=tipo_imagem,
                            )
                        except Exception as e:
                            st.warning(f"Upload '{f.name}' falhou: {e}")

            resultado_emoji = "✅" if resultado_reais >= 0 else "❌"
            st.success(
                f"{resultado_emoji} Operação **#{operacao.id}** registrada com sucesso! "
                f"Resultado: R$ {resultado_reais:,.2f}"
            )
            logger.info(f"Nova operação registrada via UI: id={operacao.id}")
