# 📊 Dashboard de Análise de Moedas Estrangeiras (SGS - Banco Central)

Este repositório contém a solução para o **Desafio Técnico** de análise comparativa de cotações, integrando Python para coleta de dados e Power BI para visualização.

---

## 🚀 Sobre o Projeto

O objetivo deste projeto é consumir dados da API do **Sistema Gerenciador de Séries Temporais (SGS)** do Banco Central do Brasil, processar as informações e gerar um dashboard interativo.

### Moedas Monitoradas:
* 💵 **Dólar (USD)**
* 💶 **Euro (EUR)**
* 💷 **Libra (GBP)**
* 💴 **Iene (JPY)**

---

## 🛠️ Tecnologias e Ferramentas

* **Python 3.x**: Linguagem principal para automação.
    * `requests`: Consumo da API REST do Banco Central.
    * `pandas`: Estruturação e limpeza dos dados.
* **Power BI**: Criação do dashboard interativo e medidas DAX.
* **GitHub**: Versionamento de código e documentação.

---

## 📂 Estrutura de Arquivos

* `coleta_dados.py`: Script Python responsável por buscar os dados do período de 2011 a 2013.
* `dados_moedas_2011_2013.csv`: Base de dados gerada pelo script.
* `Dashboard_Moedas.pbix`: Arquivo do Power BI com as visualizações e cálculos.

---

## 📈 Dashboard - Principais Funcionalidades

O dashboard foi construído seguindo as melhores práticas de UX/UI, contendo:
- **Filtros Temporais**: Seleção customizada e períodos pré-definidos.
- **Cartões de KPI**: Exibição da cotação mais recente com indicador de variação percentual (formatação condicional).
- **Gráfico de Evolução**: Comparativo histórico entre as 4 moedas simultaneamente.

---

## ⚙️ Como Executar o Script Python

1. Certifique-se de ter o Python instalado.
2. Instale as dependências necessárias:
   ```bash
   pip install requests pandas

   ---

## ✉️ Contato

Desenvolvido por **Ilmara Maruno** [![LinkedIn](linkedin.com/in/ilmara-maruno-2235a52aa)
[![E-mail](maruno.ilmara@gmail.com)
