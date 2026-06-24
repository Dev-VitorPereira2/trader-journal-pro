# 📊 Trader Journal Pro

> Diário de Trader Profissional — registre, analise e evolua suas operações financeiras.

![Python](https://img.shields.io/badge/Python-3.13+-blue?logo=python)
![Streamlit](https://img.shields.io/badge/Streamlit-1.35-red?logo=streamlit)
![MySQL](https://img.shields.io/badge/MySQL-8+-orange?logo=mysql)
![SQLAlchemy](https://img.shields.io/badge/SQLAlchemy-2.x-green)
![License](https://img.shields.io/badge/License-MIT-lightgrey)

---

## 📋 Sobre o Projeto

O **Trader Journal Pro** é um sistema completo de diário de operações financeiras, construído com arquitetura profissional e pronto para evolução contínua.

### O que você pode fazer:

- ✅ Registrar operações com todos os detalhes (entrada, stop, take, resultado, emoção, estratégia)
- 📊 Visualizar KPIs em tempo real (Profit Factor, Expectância, Taxa de Acerto, etc.)
- 📈 Analisar curva de capital, resultado por período, estratégia, ativo, horário
- 🧠 Acompanhar o impacto das emoções no resultado
- 📸 Fazer upload de prints/screenshots das operações
- 🔍 Filtrar e editar o histórico completo

---

## 🛠️ Stack Tecnológica

| Camada | Tecnologia |
|--------|-----------|
| Backend | Python 3.13+ |
| Banco de Dados | MySQL 8+ |
| ORM | SQLAlchemy 2.x |
| Dashboard | Streamlit |
| Analytics | Pandas |
| Gráficos | Plotly |
| Validação | Pydantic v2 |
| Configurações | Pydantic Settings |
| Upload de Imagens | Pillow |
| Logs | Logging + RotatingFileHandler |
| Testes | pytest |

---

## 🏛️ Arquitetura

```
Clean Architecture + Repository Pattern + Service Layer + DTO Pattern
```

```
trader_journal_pro/
├── config/               # Configurações e logging
│   ├── settings.py       # Pydantic Settings (.env)
│   └── logging_config.py # RotatingFileHandler
├── database/             # Conexão e inicialização
│   ├── base.py           # DeclarativeBase + TimestampMixin
│   ├── connection.py     # Engine, Session, context manager
│   └── init_db.py        # Criação de tabelas e seed padrão
├── models/               # Entidades SQLAlchemy
│   ├── operacao.py
│   ├── estrategia.py
│   ├── emocao.py
│   └── upload.py
├── repositories/         # Camada de acesso a dados
│   ├── base_repository.py
│   ├── operacao_repository.py
│   ├── estrategia_repository.py
│   ├── emocao_repository.py
│   └── upload_repository.py
├── services/             # Regras de negócio
│   ├── operacao_service.py
│   ├── estrategia_service.py
│   ├── emocao_service.py
│   ├── upload_service.py
│   ├── analytics_service.py  # KPIs, gráficos, insights
│   └── ai_analysis_service.py # Abstração IA (OpenAI/Claude/Gemini)
├── dto/                  # Data Transfer Objects (Pydantic)
│   ├── operacao_dto.py
│   ├── estrategia_dto.py
│   └── emocao_dto.py
├── pages/                # Telas Streamlit
│   ├── components.py     # KPI cards, gráficos reutilizáveis
│   ├── dashboard.py      # Visão geral
│   ├── nova_operacao.py  # Formulário de registro
│   ├── historico.py      # Histórico com filtros e edição
│   ├── estatisticas.py   # Analytics avançado
│   ├── psicologia.py     # Análise de emoções
│   └── configuracoes.py  # Estratégias, emoções, sistema
├── scripts/
│   ├── create_db.sql         # Schema MySQL manual
│   └── seed_sample_data.py   # Dados de exemplo
├── tests/
│   ├── conftest.py           # Fixtures (SQLite in-memory)
│   ├── test_repositories.py
│   ├── test_services.py
│   └── test_analytics.py
├── uploads/              # Arquivos de imagem (gitignored)
├── logs/                 # Logs rotativos (gitignored)
├── app.py                # Entrypoint Streamlit
├── requirements.txt
└── .env.example
```

---

## ⚙️ Instalação

### 1. Pré-requisitos

- Python 3.13+
- MySQL 8+
- Git

### 2. Clonar o repositório

```bash
git clone https://github.com/seu-usuario/trader-journal-pro.git
cd trader-journal-pro
```

### 3. Criar e ativar ambiente virtual

```bash
# Linux / macOS
python3 -m venv .venv
source .venv/bin/activate

# Windows
python -m venv .venv
.venv\Scripts\activate
```

### 4. Instalar dependências

```bash
pip install -r requirements.txt
```

---

## 🗄️ Configuração do Banco de Dados

### Opção A — Automática (recomendada)

O `init_db.py` cria as tabelas e popula os dados padrão automaticamente ao iniciar o app.

Só configure o `.env` e execute:

```bash
cp .env.example .env
# Edite .env com suas credenciais MySQL
```

```env
DB_HOST=localhost
DB_PORT=3306
DB_USER=root
DB_PASSWORD=sua_senha_aqui
DB_NAME=trader_journal
APP_ENV=development
LOG_LEVEL=INFO
UPLOAD_DIR=uploads
```

### Opção B — Script SQL manual

```bash
mysql -u root -p < scripts/create_db.sql
```

---

## 🚀 Execução

### Iniciar o dashboard

```bash
streamlit run app.py
```

Acesse em: **http://localhost:8501**

### Popular com dados de exemplo (opcional)

```bash
python scripts/seed_sample_data.py
```

---

## 🧪 Testes

```bash
# Rodar todos os testes
pytest

# Com cobertura
pytest --cov=. --cov-report=html

# Apenas um arquivo
pytest tests/test_analytics.py -v
```

> Os testes usam **SQLite in-memory**, não precisam de MySQL configurado.

---

## 📊 KPIs Calculados

| KPI | Descrição |
|-----|-----------|
| Resultado Líquido | Soma de todas as operações |
| Taxa de Acerto | % de operações lucrativas |
| Profit Factor | Lucro bruto / Prejuízo bruto |
| Expectância Matemática | (Taxa acerto × Média ganho) − (Taxa perda × Média perda) |
| Melhor / Pior Operação | Resultado máximo e mínimo |
| Sequência de Ganhos/Perdas | Maior consecutivo |

---

## 🤖 Integração com IA (preparada)

O arquivo `services/ai_analysis_service.py` define a abstração completa para futura integração com:

- **OpenAI** (GPT-4o)
- **Anthropic Claude**
- **Google Gemini**

Para ativar um provider, basta instanciar:

```python
from services.ai_analysis_service import AIAnalysisService, AIProvider

service = AIAnalysisService(
    provider=AIProvider.ANTHROPIC,
    api_key="sua-chave-aqui"
)
response = service.analisar_performance(kpis)
```

---

## 🔮 Próximos Passos

- [ ] **FastAPI** — expor endpoints REST para integração com apps mobile
- [ ] **Importação CSV/Excel** — importar operações de planilhas de corretoras
- [ ] **Integração com corretoras** — WebSocket para preços em tempo real
- [ ] **IA Ativa** — análise automática de performance com OpenAI/Claude/Gemini
- [ ] **Alembic** — versionamento de migrações do banco
- [ ] **Docker** — containerização completa
- [ ] **Multi-usuário** — autenticação e isolamento de dados
- [ ] **Mobile** — app React Native consumindo a API FastAPI
- [ ] **Relatórios PDF** — exportação de performance mensal
- [ ] **Alertas** — notificações de metas e limites de perda diária

---

## 📝 Licença

MIT — sinta-se livre para usar, estudar e evoluir.

---

## 👨‍💻 Autor

Desenvolvido como projeto profissional de portfólio em Engenharia de Software.
Stack: Clean Architecture · Python · SQLAlchemy · MySQL · Streamlit · Plotly · Pydantic
