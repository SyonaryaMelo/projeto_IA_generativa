# 🤖 Projeto ETL com Python - IA Generativa

## 📌 Visão Geral

Este projeto implementa um pipeline de **ETL (Extract, Transform, Load)** utilizando Python e Pandas, com foco em simular um fluxo de engenharia de dados aplicado a um cenário de processamento de dados estruturados.

O objetivo é ler dados brutos, realizar transformações de limpeza e padronização e gerar um conjunto final de dados processados para uso posterior.

---

## ⚙️ Fluxo do Projeto

O pipeline segue três etapas principais:

### 1️⃣ Extração (Extract)
Leitura de arquivos CSV contendo dados brutos e semi-estruturados.

### 2️⃣ Transformação (Transform)
Processamento dos dados com:
- Limpeza de valores ausentes
- Padronização de textos
- Ajustes estruturais nos datasets

### 3️⃣ Carga (Load)
Armazenamento dos dados tratados em arquivos finais organizados para consumo.

---

## 📁 Estrutura Completa do Projeto
projeto-ia-relativa-generativa/
│
├── .venv/
│
├── banco/
│ └── dados_final.csv
│
├── data/
│ ├── processed/
│ │ └── dados_limpos.csv
│ │
│ └── raw/
│ └── dados_bruto.csv
│
├── src/
│ ├── exportacao.py
│ ├── load.py
│ └── transform.py
│
├── README.md
└── requirements.txt

---

## 🐍 Ambiente Virtual (venv)

O projeto utiliza ambiente virtual para isolamento das dependências.

Para criar o ambiente virtual:

python -m venv venv

Para ativar no Windows:

venv\Scripts\activate

Para ativar no Linux ou Mac:

source venv/bin/activate

---

## 📦 Instalação de Dependências

As dependências do projeto estão listadas no arquivo requirements.txt.

Para instalar:

pip install -r requirements.txt

---

## 🧠 Tecnologias Utilizadas

- Python
- Pandas
- Arquivos CSV
- Engenharia de Dados (ETL)
- Ambiente virtual (venv)

---

## 🎯 Objetivo do Projeto

Este projeto tem como objetivo praticar:

- Pipeline ETL básico
- Organização de projetos de dados
- Manipulação de dados com Pandas
- Estruturação de projetos em Python
- Boas práticas de engenharia de dados

---

## 🚀 Possíveis Melhorias

- Integração com uma IA generativa para criação automática de mensagens
- Automação do pipeline ETL
- Integração com banco de dados SQL
- Implementação de logs de execução
- Validação de qualidade de dados
- Orquestração com Airflow ou Prefect
- Deploy em nuvem (AWS ou GCP)

---

## 👨‍💻 Autor

Projeto desenvolvido para fins de estudo em Engenharia de Dados e Python, com foco em construção de pipelines ETL.