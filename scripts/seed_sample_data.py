"""
Script para popular o banco com dados de exemplo realistas.
Útil para demonstração e portfólio.

Uso: python scripts/seed_sample_data.py
"""
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from datetime import date, time
from database.init_db import init_db
from database.connection import get_db_session
from models import Operacao, Estrategia, Emocao


SAMPLE_OPERACOES = [
    # Janeiro — bom mês
    {"data": date(2025, 1, 2),  "ativo": "WINM25", "tipo": "COMPRA", "entrada": 129500, "stop": 129200, "take": 130100, "saida": 130100, "res_r": 600, "res_p": 600, "h_in": time(9, 15),  "h_out": time(10, 5),  "est": "SMC",         "em": "Confiante",   "plano": True,  "fora": False, "obs": "Setup de order block na abertura, LTF confirmou"},
    {"data": date(2025, 1, 3),  "ativo": "WINM25", "tipo": "VENDA",  "entrada": 130200, "stop": 130500, "take": 129500, "saida": 129500, "res_r": 700, "res_p": 700, "h_in": time(10, 30), "h_out": time(11, 45), "est": "Liquidity Grab","em": "Focado",      "plano": True,  "fora": False, "obs": "Grab acima da máxima anterior, sensei da liquidez"},
    {"data": date(2025, 1, 6),  "ativo": "WDOK25", "tipo": "COMPRA", "entrada": 5.93,   "stop": 5.90,   "take": 6.00,   "saida": 6.00,   "res_r": 350, "res_p": 70,  "h_in": time(9, 5),   "h_out": time(9, 40),  "est": "Price Action","em": "Neutro",      "plano": True,  "fora": False, "obs": "Candle de reversão no suporte diário"},
    {"data": date(2025, 1, 7),  "ativo": "WINM25", "tipo": "COMPRA", "entrada": 128800, "stop": 128500, "take": 129400, "saida": 128500, "res_r": -300, "res_p": -300, "h_in": time(14, 0),  "h_out": time(14, 20), "est": "SMC",         "em": "Ansioso",     "plano": False, "fora": True,  "obs": "Operou contra a tendência principal. ERRO."},
    {"data": date(2025, 1, 8),  "ativo": "WINM25", "tipo": "COMPRA", "entrada": 129100, "stop": 128800, "take": 129700, "saida": 129700, "res_r": 600, "res_p": 600, "h_in": time(10, 15), "h_out": time(11, 30), "est": "Order Block",  "em": "Confiante",   "plano": True,  "fora": False, "obs": "OB de 4H respeitado perfeitamente"},
    {"data": date(2025, 1, 9),  "ativo": "PETR4",  "tipo": "COMPRA", "entrada": 37.50,  "stop": 37.10,  "take": 38.30,  "saida": 38.30,  "res_r": 800, "res_p": 80,  "h_in": time(10, 0),  "h_out": time(14, 0),  "est": "FVG",         "em": "Focado",      "plano": True,  "fora": False, "obs": "FVG semanal preenchido"},
    {"data": date(2025, 1, 10), "ativo": "WINM25", "tipo": "VENDA",  "entrada": 129800, "stop": 130100, "take": 129200, "saida": 129900, "res_r": -100, "res_p": -100, "h_in": time(15, 0),  "h_out": time(15, 15), "est": "Breakout",    "em": "Impaciente",  "plano": False, "fora": True,  "obs": "Entrou cedo no breakout, sem confirmação"},
    # Fevereiro
    {"data": date(2025, 2, 3),  "ativo": "WINM25", "tipo": "COMPRA", "entrada": 130500, "stop": 130200, "take": 131100, "saida": 131100, "res_r": 600, "res_p": 600, "h_in": time(9, 10),  "h_out": time(10, 30), "est": "SMC",         "em": "Confiante",   "plano": True,  "fora": False, "obs": "Continuação de tendência"},
    {"data": date(2025, 2, 5),  "ativo": "WDOK25", "tipo": "VENDA",  "entrada": 6.05,   "stop": 6.08,   "take": 5.95,   "saida": 5.95,   "res_r": 500, "res_p": 100, "h_in": time(9, 5),   "h_out": time(9, 50),  "est": "Liquidity Grab","em": "Focado",    "plano": True,  "fora": False, "obs": None},
    {"data": date(2025, 2, 6),  "ativo": "WINM25", "tipo": "VENDA",  "entrada": 131000, "stop": 131300, "take": 130400, "saida": 131300, "res_r": -300, "res_p": -300, "h_in": time(11, 0),  "h_out": time(11, 20), "est": "Price Action","em": "Eufórico",    "plano": False, "fora": True,  "obs": "Operou após uma sequência de 3 ganhos. Excesso de confiança."},
    {"data": date(2025, 2, 10), "ativo": "WINM25", "tipo": "COMPRA", "entrada": 130200, "stop": 129900, "take": 130800, "saida": 130800, "res_r": 600, "res_p": 600, "h_in": time(9, 15),  "h_out": time(10, 45), "est": "Order Block",  "em": "Neutro",      "plano": True,  "fora": False, "obs": None},
    {"data": date(2025, 2, 12), "ativo": "PETR4",  "tipo": "VENDA",  "entrada": 38.80,  "stop": 39.10,  "take": 38.20,  "saida": 38.20,  "res_r": 600, "res_p": 60,  "h_in": time(10, 30), "h_out": time(13, 0),  "est": "FVG",         "em": "Confiante",   "plano": True,  "fora": False, "obs": "FVG bearish diário"},
    {"data": date(2025, 2, 14), "ativo": "WINM25", "tipo": "COMPRA", "entrada": 131500, "stop": 131200, "take": 132100, "saida": 131200, "res_r": -300, "res_p": -300, "h_in": time(14, 30), "h_out": time(14, 50), "est": "Breakout",    "em": "Medo",        "plano": True,  "fora": False, "obs": "Stop correto, tendência virou"},
    # Março
    {"data": date(2025, 3, 3),  "ativo": "WINM25", "tipo": "COMPRA", "entrada": 132000, "stop": 131700, "take": 132600, "saida": 132600, "res_r": 600, "res_p": 600, "h_in": time(9, 10),  "h_out": time(10, 20), "est": "SMC",         "em": "Confiante",   "plano": True,  "fora": False, "obs": None},
    {"data": date(2025, 3, 5),  "ativo": "WINM25", "tipo": "VENDA",  "entrada": 132800, "stop": 133100, "take": 132200, "saida": 132200, "res_r": 600, "res_p": 600, "h_in": time(10, 0),  "h_out": time(11, 15), "est": "Liquidity Grab","em": "Focado",    "plano": True,  "fora": False, "obs": None},
    {"data": date(2025, 3, 7),  "ativo": "WDOK25", "tipo": "COMPRA", "entrada": 5.80,   "stop": 5.77,   "take": 5.90,   "saida": 5.90,   "res_r": 500, "res_p": 100, "h_in": time(9, 5),   "h_out": time(9, 40),  "est": "Price Action","em": "Neutro",      "plano": True,  "fora": False, "obs": None},
    {"data": date(2025, 3, 10), "ativo": "WINM25", "tipo": "COMPRA", "entrada": 131000, "stop": 130700, "take": 131600, "saida": 130700, "res_r": -300, "res_p": -300, "h_in": time(9, 30),  "h_out": time(9, 50),  "est": "SMC",         "em": "Ansioso",     "plano": True,  "fora": False, "obs": "Stop loss atingido, mercado abriu em gap"},
    {"data": date(2025, 3, 12), "ativo": "WINM25", "tipo": "VENDA",  "entrada": 131500, "stop": 131800, "take": 130900, "saida": 130900, "res_r": 600, "res_p": 600, "h_in": time(11, 0),  "h_out": time(12, 30), "est": "Order Block",  "em": "Confiante",   "plano": True,  "fora": False, "obs": None},
    {"data": date(2025, 3, 14), "ativo": "PETR4",  "tipo": "COMPRA", "entrada": 36.50,  "stop": 36.10,  "take": 37.30,  "saida": 37.30,  "res_r": 800, "res_p": 80,  "h_in": time(10, 0),  "h_out": time(14, 30), "est": "FVG",         "em": "Confiante",   "plano": True,  "fora": False, "obs": "FVG semanal, paciência recompensada"},
]


def run():
    print("Inicializando banco de dados...")
    init_db()

    print("Inserindo dados de exemplo...")
    with get_db_session() as session:
        # Buscar mapa de estratégias e emoções
        estrategias = {e.nome: e.id for e in session.query(Estrategia).all()}
        emocoes = {e.nome: e.id for e in session.query(Emocao).all()}

        for i, dados in enumerate(SAMPLE_OPERACOES):
            est_id = estrategias.get(dados["est"])
            em_id = emocoes.get(dados["em"])

            op = Operacao(
                data_operacao=dados["data"],
                ativo=dados["ativo"],
                tipo_operacao=dados["tipo"],
                estrategia_id=est_id,
                emocao_id=em_id,
                entrada=dados.get("entrada"),
                stop_loss=dados.get("stop"),
                take_profit=dados.get("take"),
                saida=dados.get("saida"),
                resultado_reais=dados.get("res_r"),
                resultado_pontos=dados.get("res_p"),
                horario_entrada=dados.get("h_in"),
                horario_saida=dados.get("h_out"),
                quantidade_contratos=1,
                observacoes=dados.get("obs"),
                seguiu_plano=dados.get("plano", True),
                operou_fora_do_plano=dados.get("fora", False),
            )
            session.add(op)

        print(f"✅ {len(SAMPLE_OPERACOES)} operações de exemplo inseridas com sucesso!")


if __name__ == "__main__":
    run()
