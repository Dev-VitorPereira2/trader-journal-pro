"""
AI Analysis Service — Camada de abstração para futura integração com LLMs.

Preparado para: OpenAI GPT-4, Anthropic Claude, Google Gemini.
Nenhum provedor está implementado ainda. Esta camada define a interface
e o contrato que qualquer provider deve respeitar.
"""
from __future__ import annotations

from abc import ABC, abstractmethod
from dataclasses import dataclass
from typing import Optional, Dict, Any
from enum import Enum

from config.logging_config import logger


class AIProvider(str, Enum):
    OPENAI = "openai"
    ANTHROPIC = "anthropic"
    GEMINI = "gemini"
    MOCK = "mock"


@dataclass
class AIAnalysisRequest:
    prompt: str
    context: Dict[str, Any]
    max_tokens: int = 1000
    temperature: float = 0.3


@dataclass
class AIAnalysisResponse:
    provider: AIProvider
    content: str
    tokens_used: int
    success: bool
    error: Optional[str] = None


# ------------------------------------------------------------------ #
#  Abstract Provider Interface                                          #
# ------------------------------------------------------------------ #

class AIProviderInterface(ABC):
    @abstractmethod
    def analyze(self, request: AIAnalysisRequest) -> AIAnalysisResponse:
        ...

    @abstractmethod
    def health_check(self) -> bool:
        ...


# ------------------------------------------------------------------ #
#  Mock Provider (for testing)                                          #
# ------------------------------------------------------------------ #

class MockAIProvider(AIProviderInterface):
    def analyze(self, request: AIAnalysisRequest) -> AIAnalysisResponse:
        return AIAnalysisResponse(
            provider=AIProvider.MOCK,
            content=(
                "🤖 [Mock AI] Análise simulada:\n\n"
                f"Baseado no contexto fornecido, aqui está uma análise de exemplo. "
                f"Implemente um provider real (OpenAI, Claude ou Gemini) para obter "
                f"análises reais.\n\nPrompt recebido: {request.prompt[:100]}..."
            ),
            tokens_used=0,
            success=True,
        )

    def health_check(self) -> bool:
        return True


# ------------------------------------------------------------------ #
#  OpenAI Provider Stub                                                 #
# ------------------------------------------------------------------ #

class OpenAIProvider(AIProviderInterface):
    def __init__(self, api_key: str, model: str = "gpt-4o"):
        self.api_key = api_key
        self.model = model

    def analyze(self, request: AIAnalysisRequest) -> AIAnalysisResponse:
        # TODO: implement with openai>=1.0
        # from openai import OpenAI
        # client = OpenAI(api_key=self.api_key)
        # response = client.chat.completions.create(...)
        raise NotImplementedError("OpenAI provider não implementado ainda.")

    def health_check(self) -> bool:
        raise NotImplementedError


# ------------------------------------------------------------------ #
#  Anthropic Claude Provider Stub                                       #
# ------------------------------------------------------------------ #

class AnthropicProvider(AIProviderInterface):
    def __init__(self, api_key: str, model: str = "claude-opus-4-6"):
        self.api_key = api_key
        self.model = model

    def analyze(self, request: AIAnalysisRequest) -> AIAnalysisResponse:
        # TODO: implement with anthropic>=0.25
        # import anthropic
        # client = anthropic.Anthropic(api_key=self.api_key)
        # message = client.messages.create(...)
        raise NotImplementedError("Anthropic provider não implementado ainda.")

    def health_check(self) -> bool:
        raise NotImplementedError


# ------------------------------------------------------------------ #
#  Gemini Provider Stub                                                 #
# ------------------------------------------------------------------ #

class GeminiProvider(AIProviderInterface):
    def __init__(self, api_key: str, model: str = "gemini-1.5-pro"):
        self.api_key = api_key
        self.model = model

    def analyze(self, request: AIAnalysisRequest) -> AIAnalysisResponse:
        # TODO: implement with google-generativeai
        raise NotImplementedError("Gemini provider não implementado ainda.")

    def health_check(self) -> bool:
        raise NotImplementedError


# ------------------------------------------------------------------ #
#  AI Analysis Service (Facade)                                         #
# ------------------------------------------------------------------ #

class AIAnalysisService:
    """
    Facade que expõe análise de IA para o restante da aplicação.
    Troca de provider sem alterar código cliente.
    """

    _PROVIDERS: Dict[AIProvider, type] = {
        AIProvider.OPENAI: OpenAIProvider,
        AIProvider.ANTHROPIC: AnthropicProvider,
        AIProvider.GEMINI: GeminiProvider,
        AIProvider.MOCK: MockAIProvider,
    }

    def __init__(self, provider: AIProvider = AIProvider.MOCK, api_key: Optional[str] = None, **kwargs):
        self._provider_enum = provider
        ProviderClass = self._PROVIDERS[provider]
        if provider == AIProvider.MOCK:
            self._provider = ProviderClass()
        else:
            if not api_key:
                raise ValueError(f"API key obrigatória para provider {provider.value}")
            self._provider = ProviderClass(api_key=api_key, **kwargs)

        logger.info(f"AIAnalysisService inicializado com provider: {provider.value}")

    def analisar_performance(self, kpis: Dict[str, Any]) -> AIAnalysisResponse:
        prompt = (
            "Você é um analista de trading profissional. "
            "Analise os KPIs a seguir e forneça insights acionáveis "
            "para melhorar a performance do trader:\n\n"
            f"{kpis}"
        )
        request = AIAnalysisRequest(prompt=prompt, context=kpis)
        return self._provider.analyze(request)

    def analisar_psicologia(self, emocoes_data: Dict[str, Any]) -> AIAnalysisResponse:
        prompt = (
            "Analise o perfil psicológico deste trader com base nos dados de emoção e resultado. "
            "Identifique padrões comportamentais e sugira técnicas de psicologia do trading:\n\n"
            f"{emocoes_data}"
        )
        request = AIAnalysisRequest(prompt=prompt, context=emocoes_data)
        return self._provider.analyze(request)

    def sugerir_melhoria_estrategia(self, estrategia_data: Dict[str, Any]) -> AIAnalysisResponse:
        prompt = (
            "Com base nos dados de performance por estratégia, indique "
            "quais estratégias devem ser priorizadas, quais devem ser abandonadas "
            "e quais ajustes podem ser feitos:\n\n"
            f"{estrategia_data}"
        )
        request = AIAnalysisRequest(prompt=prompt, context=estrategia_data)
        return self._provider.analyze(request)

    def health_check(self) -> bool:
        return self._provider.health_check()
