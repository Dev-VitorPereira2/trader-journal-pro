"""
Analytics Service — responde perguntas de performance sobre as operações.
"""
from __future__ import annotations

from typing import Dict, List, Any, Optional
import pandas as pd
from sqlalchemy.orm import Session

from repositories.operacao_repository import OperacaoRepository
from config.logging_config import logger


class AnalyticsService:
    def __init__(self, session: Session):
        self._repo = OperacaoRepository(session)
        self._df: Optional[pd.DataFrame] = None

    # ------------------------------------------------------------------ #
    #  Internal helpers                                                     #
    # ------------------------------------------------------------------ #

    def _load_df(self, force: bool = False) -> pd.DataFrame:
        if self._df is not None and not force:
            return self._df

        operacoes = self._repo.get_all_with_relations()
        if not operacoes:
            self._df = pd.DataFrame()
            return self._df

        rows = []
        for op in operacoes:
            rows.append(
                {
                    "id": op.id,
                    "data": pd.to_datetime(op.data_operacao),
                    "ativo": op.ativo,
                    "tipo": op.tipo_operacao,
                    "estrategia": op.estrategia.nome if op.estrategia else "Sem estratégia",
                    "emocao": op.emocao.nome if op.emocao else "Sem emoção",
                    "entrada": op.entrada,
                    "saida": op.saida,
                    "resultado_reais": op.resultado_reais or 0.0,
                    "resultado_pontos": op.resultado_pontos or 0.0,
                    "horario_entrada": op.horario_entrada,
                    "seguiu_plano": op.seguiu_plano,
                    "operou_fora": op.operou_fora_do_plano,
                    "contratos": op.quantidade_contratos or 1,
                }
            )

        df = pd.DataFrame(rows)
        df["dia_semana"] = df["data"].dt.day_name()
        df["mes"] = df["data"].dt.to_period("M").astype(str)
        df["semana"] = df["data"].dt.to_period("W").astype(str)
        df["ganho"] = df["resultado_reais"] > 0
        df["hora"] = df["horario_entrada"].apply(
            lambda t: t.hour if t else None
        )
        self._df = df
        return self._df

    # ------------------------------------------------------------------ #
    #  KPIs                                                                 #
    # ------------------------------------------------------------------ #

    def get_kpis(self) -> Dict[str, Any]:
        df = self._load_df(force=True)
        if df.empty:
            return self._kpis_vazios()

        total_ops = len(df)
        ganhos = df[df["resultado_reais"] > 0]["resultado_reais"]
        perdas = df[df["resultado_reais"] < 0]["resultado_reais"]

        lucro_total = ganhos.sum()
        prejuizo_total = abs(perdas.sum())
        resultado_liquido = df["resultado_reais"].sum()
        taxa_acerto = len(ganhos) / total_ops * 100 if total_ops else 0

        avg_ganho = ganhos.mean() if not ganhos.empty else 0
        avg_perda = abs(perdas.mean()) if not perdas.empty else 0
        profit_factor = lucro_total / prejuizo_total if prejuizo_total else float("inf")
        expectancia = (taxa_acerto / 100 * avg_ganho) - ((1 - taxa_acerto / 100) * avg_perda)

        melhor = df.loc[df["resultado_reais"].idxmax()]
        pior = df.loc[df["resultado_reais"].idxmin()]

        seq_ganhos = self._max_sequencia(df, True)
        seq_perdas = self._max_sequencia(df, False)

        return {
            "total_operacoes": total_ops,
            "lucro_total": lucro_total,
            "prejuizo_total": prejuizo_total,
            "resultado_liquido": resultado_liquido,
            "taxa_acerto": round(taxa_acerto, 2),
            "profit_factor": round(profit_factor, 2),
            "expectancia": round(expectancia, 2),
            "media_ganho": round(avg_ganho, 2),
            "media_perda": round(avg_perda, 2),
            "melhor_operacao": round(melhor["resultado_reais"], 2),
            "melhor_ativo": melhor["ativo"],
            "pior_operacao": round(pior["resultado_reais"], 2),
            "pior_ativo": pior["ativo"],
            "sequencia_ganhos": seq_ganhos,
            "sequencia_perdas": seq_perdas,
            "operacoes_ganho": len(ganhos),
            "operacoes_perda": len(perdas),
        }

    def _kpis_vazios(self) -> Dict[str, Any]:
        return {
            "total_operacoes": 0, "lucro_total": 0.0, "prejuizo_total": 0.0,
            "resultado_liquido": 0.0, "taxa_acerto": 0.0, "profit_factor": 0.0,
            "expectancia": 0.0, "media_ganho": 0.0, "media_perda": 0.0,
            "melhor_operacao": 0.0, "melhor_ativo": "-", "pior_operacao": 0.0,
            "pior_ativo": "-", "sequencia_ganhos": 0, "sequencia_perdas": 0,
            "operacoes_ganho": 0, "operacoes_perda": 0,
        }

    def _max_sequencia(self, df: pd.DataFrame, ganho: bool) -> int:
        """Calcula a maior sequência consecutiva de ganhos ou perdas."""
        series = df.sort_values("data")["resultado_reais"]
        max_seq = current = 0
        for val in series:
            if (ganho and val > 0) or (not ganho and val < 0):
                current += 1
                max_seq = max(max_seq, current)
            else:
                current = 0
        return max_seq

    # ------------------------------------------------------------------ #
    #  Curva de Capital                                                     #
    # ------------------------------------------------------------------ #

    def get_curva_capital(self) -> pd.DataFrame:
        df = self._load_df()
        if df.empty:
            return pd.DataFrame(columns=["data", "resultado_acumulado"])
        df_sorted = df.sort_values("data")[["data", "resultado_reais"]].copy()
        df_sorted["resultado_acumulado"] = df_sorted["resultado_reais"].cumsum()
        return df_sorted

    # ------------------------------------------------------------------ #
    #  Resultado por período                                                #
    # ------------------------------------------------------------------ #

    def get_resultado_diario(self) -> pd.DataFrame:
        df = self._load_df()
        if df.empty:
            return pd.DataFrame()
        return (
            df.groupby("data")["resultado_reais"]
            .sum()
            .reset_index()
            .rename(columns={"resultado_reais": "resultado"})
        )

    def get_resultado_semanal(self) -> pd.DataFrame:
        df = self._load_df()
        if df.empty:
            return pd.DataFrame()
        return (
            df.groupby("semana")["resultado_reais"]
            .sum()
            .reset_index()
            .rename(columns={"resultado_reais": "resultado"})
        )

    def get_resultado_mensal(self) -> pd.DataFrame:
        df = self._load_df()
        if df.empty:
            return pd.DataFrame()
        return (
            df.groupby("mes")["resultado_reais"]
            .sum()
            .reset_index()
            .rename(columns={"resultado_reais": "resultado"})
        )

    # ------------------------------------------------------------------ #
    #  Por dimensão                                                         #
    # ------------------------------------------------------------------ #

    def get_resultado_por_estrategia(self) -> pd.DataFrame:
        df = self._load_df()
        if df.empty:
            return pd.DataFrame()
        g = df.groupby("estrategia")["resultado_reais"].agg(["sum", "count", "mean"])
        g.columns = ["resultado_total", "total_ops", "media"]
        return g.reset_index()

    def get_resultado_por_ativo(self) -> pd.DataFrame:
        df = self._load_df()
        if df.empty:
            return pd.DataFrame()
        g = df.groupby("ativo")["resultado_reais"].agg(["sum", "count", "mean"])
        g.columns = ["resultado_total", "total_ops", "media"]
        return g.reset_index().sort_values("resultado_total", ascending=False)

    def get_resultado_por_horario(self) -> pd.DataFrame:
        df = self._load_df()
        if df.empty:
            return pd.DataFrame()
        df_h = df.dropna(subset=["hora"])
        if df_h.empty:
            return pd.DataFrame()
        g = df_h.groupby("hora")["resultado_reais"].agg(["sum", "count", "mean"])
        g.columns = ["resultado_total", "total_ops", "media"]
        return g.reset_index().sort_values("hora")

    def get_resultado_por_dia_semana(self) -> pd.DataFrame:
        df = self._load_df()
        if df.empty:
            return pd.DataFrame()
        order = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
        g = df.groupby("dia_semana")["resultado_reais"].agg(["sum", "count", "mean"])
        g.columns = ["resultado_total", "total_ops", "media"]
        g = g.reindex([d for d in order if d in g.index])
        return g.reset_index()

    # ------------------------------------------------------------------ #
    #  Psicologia                                                           #
    # ------------------------------------------------------------------ #

    def get_analise_emocoes(self) -> pd.DataFrame:
        df = self._load_df()
        if df.empty:
            return pd.DataFrame()

        g = df.groupby("emocao").agg(
            resultado_total=("resultado_reais", "sum"),
            total_ops=("resultado_reais", "count"),
            media=("resultado_reais", "mean"),
            ganhos=("ganho", "sum"),
        ).reset_index()
        g["taxa_acerto"] = (g["ganhos"] / g["total_ops"] * 100).round(2)
        return g.sort_values("resultado_total", ascending=False)

    # ------------------------------------------------------------------ #
    #  Insights                                                             #
    # ------------------------------------------------------------------ #

    def get_insights(self) -> List[str]:
        df = self._load_df()
        if df.empty:
            return ["Nenhuma operação registrada ainda."]

        insights = []
        kpis = self.get_kpis()

        if kpis["taxa_acerto"] >= 60:
            insights.append(f"✅ Taxa de acerto acima de 60% ({kpis['taxa_acerto']}%) — excelente consistência.")
        elif kpis["taxa_acerto"] < 40:
            insights.append(f"⚠️ Taxa de acerto baixa ({kpis['taxa_acerto']}%) — revise setups e gestão de risco.")

        if kpis["profit_factor"] >= 2:
            insights.append(f"💰 Profit Factor de {kpis['profit_factor']} — sistema lucrativo e robusto.")
        elif kpis["profit_factor"] < 1:
            insights.append(f"🔴 Profit Factor abaixo de 1 ({kpis['profit_factor']}) — sistema no prejuízo.")

        # Melhor estratégia
        est_df = self.get_resultado_por_estrategia()
        if not est_df.empty:
            melhor_est = est_df.loc[est_df["resultado_total"].idxmax()]
            insights.append(
                f"🏆 Melhor estratégia: {melhor_est['estrategia']} "
                f"(R$ {melhor_est['resultado_total']:.2f} em {int(melhor_est['total_ops'])} ops)"
            )

        # Melhor ativo
        ativo_df = self.get_resultado_por_ativo()
        if not ativo_df.empty:
            melhor_ativo = ativo_df.iloc[0]
            insights.append(
                f"📈 Ativo mais lucrativo: {melhor_ativo['ativo']} (R$ {melhor_ativo['resultado_total']:.2f})"
            )

        # Emoção mais prejudicial
        emocao_df = self.get_analise_emocoes()
        if not emocao_df.empty:
            pior_emocao = emocao_df.loc[emocao_df["resultado_total"].idxmin()]
            if pior_emocao["resultado_total"] < 0:
                insights.append(
                    f"😰 Emoção mais prejudicial: {pior_emocao['emocao']} "
                    f"(R$ {pior_emocao['resultado_total']:.2f})"
                )

        # Seguiu plano?
        fora_plano = df[df["operou_fora"] == True]
        if not fora_plano.empty:
            prejuizo_fora = fora_plano["resultado_reais"].sum()
            insights.append(
                f"📋 Operações fora do plano: {len(fora_plano)} "
                f"(resultado: R$ {prejuizo_fora:.2f})"
            )

        return insights

    def get_distribuicao_resultados(self) -> pd.DataFrame:
        df = self._load_df()
        if df.empty:
            return pd.DataFrame()
        return df[["resultado_reais"]].copy()
