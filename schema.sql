-- Schema SQL para o Banco de Dados de Diárias do Uber (SQLite)
-- Gerado em: 2026-05-28

CREATE TABLE IF NOT EXISTS diarias (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    data_registro TEXT NOT NULL,
    valor_total_diaria NUMERIC NOT NULL,
    data DATE NOT NULL,
    despesas NUMERIC,
    motivo_despesa TEXT
);