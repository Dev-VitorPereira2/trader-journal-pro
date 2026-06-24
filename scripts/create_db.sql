-- ============================================================
-- Trader Journal Pro — Schema MySQL 8+
-- Execute este script para criar o banco e as tabelas manualmente.
-- SQLAlchemy também cria automaticamente via init_db.py
-- ============================================================

CREATE DATABASE IF NOT EXISTS trader_journal
    CHARACTER SET utf8mb4
    COLLATE utf8mb4_unicode_ci;

USE trader_journal;

-- ── Estratégias ── --
CREATE TABLE IF NOT EXISTS estrategias (
    id          INT            NOT NULL AUTO_INCREMENT,
    nome        VARCHAR(150)   NOT NULL,
    descricao   TEXT,
    PRIMARY KEY (id),
    UNIQUE KEY uq_estrategia_nome (nome)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- ── Emoções ── --
CREATE TABLE IF NOT EXISTS emocoes (
    id   INT         NOT NULL AUTO_INCREMENT,
    nome VARCHAR(100) NOT NULL,
    PRIMARY KEY (id),
    UNIQUE KEY uq_emocao_nome (nome)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- ── Operações ── --
CREATE TABLE IF NOT EXISTS operacoes (
    id                    INT           NOT NULL AUTO_INCREMENT,
    data_operacao         DATE          NOT NULL,
    ativo                 VARCHAR(20)   NOT NULL,
    tipo_operacao         VARCHAR(10)   NOT NULL COMMENT 'COMPRA | VENDA',
    estrategia_id         INT,
    emocao_id             INT,
    entrada               DOUBLE,
    stop_loss             DOUBLE,
    take_profit           DOUBLE,
    saida                 DOUBLE,
    resultado_reais       DOUBLE,
    resultado_pontos      DOUBLE,
    horario_entrada       TIME,
    horario_saida         TIME,
    quantidade_contratos  INT           DEFAULT 1,
    observacoes           TEXT,
    seguiu_plano          TINYINT(1)    DEFAULT 1,
    operou_fora_do_plano  TINYINT(1)    DEFAULT 0,
    created_at            DATETIME      NOT NULL DEFAULT CURRENT_TIMESTAMP,
    updated_at            DATETIME      NOT NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    PRIMARY KEY (id),
    INDEX idx_operacao_data            (data_operacao),
    INDEX idx_operacao_ativo           (ativo),
    INDEX idx_operacao_estrategia      (estrategia_id),
    INDEX idx_operacao_emocao          (emocao_id),
    INDEX idx_operacao_data_ativo      (data_operacao, ativo),
    INDEX idx_operacao_resultado       (resultado_reais),
    CONSTRAINT fk_op_estrategia FOREIGN KEY (estrategia_id) REFERENCES estrategias (id) ON DELETE SET NULL,
    CONSTRAINT fk_op_emocao     FOREIGN KEY (emocao_id)     REFERENCES emocoes    (id) ON DELETE SET NULL,
    CONSTRAINT chk_tipo_operacao CHECK (tipo_operacao IN ('COMPRA', 'VENDA'))
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- ── Uploads ── --
CREATE TABLE IF NOT EXISTS uploads (
    id               INT          NOT NULL AUTO_INCREMENT,
    operacao_id      INT          NOT NULL,
    tipo_imagem      VARCHAR(50)           COMMENT 'entrada | saida | setup | outro',
    caminho_arquivo  VARCHAR(500) NOT NULL,
    created_at       DATETIME     NOT NULL DEFAULT CURRENT_TIMESTAMP,
    updated_at       DATETIME     NOT NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    PRIMARY KEY (id),
    INDEX idx_upload_operacao (operacao_id),
    CONSTRAINT fk_upload_operacao FOREIGN KEY (operacao_id) REFERENCES operacoes (id) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- ── Seed padrão ── --
INSERT IGNORE INTO emocoes (nome) VALUES
    ('Confiante'), ('Ansioso'), ('Medo'), ('Eufórico'),
    ('Neutro'), ('Frustrado'), ('Focado'), ('Impaciente');

INSERT IGNORE INTO estrategias (nome, descricao) VALUES
python -m venv .venv
.venv\Scripts\Activate.ps1

SELECT 'Schema Trader Journal Pro criado com sucesso!' AS status;
