-- ========================================================
-- SCRIPT DE CRIAÇÃO DO BANCO DE DADOS - CALCTUTOR
-- ========================================================

-- Criar o banco de dados caso não exista
CREATE DATABASE IF NOT EXISTS calctutor;
USE calctutor;

-- 1. Tabela de Alunos (Base para as outras tabelas)
CREATE TABLE IF NOT EXISTS alunos (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nome VARCHAR(100) NOT NULL,
    email VARCHAR(150) UNIQUE NOT NULL,
    senha VARCHAR(255) NOT NULL, -- Coluna adicionada para o sistema de login
    curso VARCHAR(100),
    nivel_conhecimento ENUM('Iniciante', 'Intermediario', 'Avancado') DEFAULT 'Iniciante',
    data_cadastro DATETIME DEFAULT CURRENT_TIMESTAMP
);

-- 2. Catálogo de Assuntos (Para filtros e integridade do Dashboard)
CREATE TABLE IF NOT EXISTS assuntos (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nome VARCHAR(100) NOT NULL UNIQUE
);

-- 3. Tabela de Conversas (Histórico do Chatbot)
CREATE TABLE IF NOT EXISTS conversas (
    id INT AUTO_INCREMENT PRIMARY KEY,
    aluno_id INT NOT NULL,
    pergunta TEXT NOT NULL,
    resposta LONGTEXT NOT NULL,
    data_hora DATETIME DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (aluno_id) REFERENCES alunos(id) ON DELETE CASCADE
);

-- 4. Tabela de Dificuldades (Alimentada pela classificação do GPT)
CREATE TABLE IF NOT EXISTS dificuldades (
    id INT AUTO_INCREMENT PRIMARY KEY,
    aluno_id INT NOT NULL,
    assunto VARCHAR(100) NOT NULL,
    subassunto VARCHAR(100),
    nivel_dificuldade ENUM('Baixo', 'Medio', 'Alto'),
    tipo_duvida VARCHAR(100), -- Ex: Conceitual, Prática/Exercício
    data_hora DATETIME DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (aluno_id) REFERENCES alunos(id) ON DELETE CASCADE
);

-- 5. Histórico de Exercícios Gerados
CREATE TABLE IF NOT EXISTS exercicios (
    id INT AUTO_INCREMENT PRIMARY KEY,
    aluno_id INT NOT NULL,
    tema VARCHAR(100) NOT NULL,
    enunciado TEXT NOT NULL,
    resolvido BOOLEAN DEFAULT FALSE,
    data_hora DATETIME DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (aluno_id) REFERENCES alunos(id) ON DELETE CASCADE
);

-- 6. Tabela de Desempenho (Estatísticas Consolidadas por Aluno)
CREATE TABLE IF NOT EXISTS desempenho (
    id INT AUTO_INCREMENT PRIMARY KEY,
    aluno_id INT NOT NULL,
    assunto VARCHAR(100) NOT NULL,
    total_duvidas INT DEFAULT 0,
    ultima_atualizacao DATETIME DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    FOREIGN KEY (aluno_id) REFERENCES alunos(id) ON DELETE CASCADE,
    UNIQUE KEY aluno_assunto (aluno_id, assunto) -- Evita duplicar a mesma matéria para o mesmo aluno
);

-- ========================================================
-- INSERÇÃO DE DADOS INICIAIS (CARGA DO CATÁLOGO)
-- ========================================================

INSERT INTO assuntos (nome) VALUES 
('Fundamentos Matemáticos'),
('Limites e Continuidade'),
('Derivadas'),
('Aplicações das Derivadas'),
('Integrais'),
('Aplicações em Ciência de Dados')
ON DUPLICATE KEY UPDATE nome=nome;