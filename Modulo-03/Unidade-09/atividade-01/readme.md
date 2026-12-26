# 📋 Atividade 01: Inventário e Auditoria de Artefatos do Projeto — PRF 2025

![Módulo 03](https://img.shields.io/badge/M%C3%B3dulo-03-6C63FF?style=for-the-badge)
![Unidade 09](https://img.shields.io/badge/Unidade-09%20(AP1)-0078D4?style=for-the-badge)
![CRISP-DM](https://img.shields.io/badge/Metodologia-CRISP--DM-217346?style=for-the-badge)
![Status](https://img.shields.io/badge/Entrega-Checklist%20de%20Invent%C3%A1rio-brightgreen?style=for-the-badge)

* **Módulo:** Módulo 03 — Unidade 09 (Projeto Prático Final)
* **Repositório auditado:** `projeto_prf_2025_grupo01/`
* **Base de referência:** Polícia Rodoviária Federal — PRF 2025 (`72.529` acidentes; `5.210` fatais; taxa global = `7,18%`)
* **Entregável:** `Checklist_Inventario_PRF_2025.docx`

Esta atividade realiza o **inventário e a auditoria completa dos 13 artefatos essenciais** do projeto PRF 2025 ao longo das fases do **CRISP-DM**, mapeando o estado atual do repositório `projeto_prf_2025_grupo01/` e registrando as pendências objetivas para o fechamento da entrega final.

---

## 📊 Panorama Atual do Inventário

| Indicador | Quantidade | Percentual |
| :--- | :---: | :---: |
| **Total de artefatos auditados** | `13` | `100%` |
| **Completos** | `6` | `46%` |
| **Incompletos** | `5` | `38%` |
| **Ausentes** | `2` | `15%` |

---

## ✅ 1. Checklist de Arquivos e Status por Artefato

| # | Artefato | Pasta / Local | Fase CRISP-DM | Arquivo de Referência | Status | Verificação e Pendência Objetiva |
| :---: | :--- | :--- | :--- | :--- | :---: | :--- |
| **1** | Plano analítico (M1) | `01_plano_analitico/` | Compreensão do negócio | `Planejamento_Estrategico_PRF_2025_Preenchido.docx` | **Completo** | Gerado e revisado com os 9 blocos, matriz de 7 perguntas e ajuste na Pergunta 2 (dois gráficos separados em vez de dois eixos). |
| **2** | Exploração em Excel (M2) | `02_exploracao_excel/` | Compreensão dos dados | `dados_prf_BI.xlsx` | **Completo** | Contém dados, abas de resumo e dashboard. Ação recomendada: auditar fórmulas antes da entrega final. |
| **3** | Consultas SQL (M3) | `03_sql/` | Compreensão dos dados | `Modulo_3-SQL_DuckDB_corrigido.sql` | **Incompleto** | Na versão anterior faltavam codificação e nome correto de coluna. Pendência: substituir pela versão corrigida e validar execução na base oficial. |
| **4** | Preparação em Python (M4) | `04_python/` | Preparação dos dados | `Modulo_4-Python_Preparacao_Dados.py` | **Incompleto** | Na versão anterior, `26.675` valores de `km` (`36,8%`) viraram nulo pela vírgula decimal. Pendência: usar o script corrigido e reexecutar. |
| **5** | Base analítica | `dados_tratados/` | Preparação dos dados | `dados_prf_limpo.csv` | **Incompleto** | `72.529` linhas, mas sem `acidente_fatal`, `total_vitimas` e `indice_gravidade` na versão antiga. Pendência: gerar via script corrigido do M4. |
| **6** | Base modelável | `dados_tratados/` | Preparação dos dados | Gerada pelo script do M4 | **Completo** | Auditada sem vazamento de dados (*data leakage*). |
| **7** | Dicionário resumido | `dados_tratados/` | Compreensão dos dados | Gerado pelo script do M4 | **Incompleto** | Cobre 5 variáveis e não explica `uso_solo`. Pendência: usar a versão ampliada dos anexos. |
| **8** | EDA e bivariada (M5) | `05_eda/` | Compreensão dos dados | `Relatorio_Analitico_EDA.docx`; `EDA_PRF_2025_Acidentes.ipynb` | **Completo** | Alvo (`acidente_fatal`), análises bivariadas, cruzamentos e limitações presentes. |
| **9** | Dashboard Power BI (M6) | `06_dashboard/` | Comunicação | `dashboard_prf_2025.pbix` e PDF das telas | **Ausente** | Apenas planejamento e gabarito localizados. Pendência: construir ou localizar o `.pbix`, apontar para a base corrigida e validar KPIs. |
| **10** | Árvore e regras (M7) | `07_arvore_regras/` | Modelagem e avaliação | `Atividade-4.ipynb`; `Atividade-5.ipynb`; `arvore_v3.png`; `regras_priorizadas.xlsx` | **Completo** | 14 regras extraídas (5 principais com cob. ≥ 1% + Regra A), métricas de Cobertura, Confiança e Lift validadas no teste. |
| **11** | Relatório gerencial (M8) | `08_relatorio/` | Comunicação | `relatorio_gerencial.pdf` | **Incompleto** | Sumário comentado, quadro comparativo EDA × árvore, 3 resultados e 2 regras gerenciais prontos. Pendência: consolidar tudo no PDF final de 5 a 8 páginas. |
| **12** | Apresentação executiva (M9) | `09_apresentacao/` | Comunicação | `apresentacao_final.pptx` | **Ausente** | Há apenas decks de EDA (sem árvore/Lift). Pendência: montar os 10 slides executivos aproveitando os gráficos existentes. |
| **13** | README | Raiz (`/`) | Todas | `README.md` | **Completo** | Gerado e pronto na raiz do repositório, cobrindo estrutura, reprodutibilidade, achados, regras da árvore e cautelas metodológicas. |

---

## 🎯 2. Plano de Ação — Pendências Prioritárias

| Prioridade | Pendência | Ação Necessária | Responsável Sugerido | Prazo |
| :--- | :--- | :--- | :--- | :---: |
| **Prioridade 1** | Dashboard Power BI (`06_dashboard/`) | Construir ou localizar o arquivo `dashboard_prf_2025.pbix`, conectar à base analítica corrigida (`dados_prf_limpo.csv`) e conferir os totais globais (`72.529` acidentes; `5.210` fatais; `7,18%`). | Responsável pelo dashboard | A definir |
| **Prioridade 2** | Relatório gerencial final (`08_relatorio/`) | Diagramar em `relatorio_gerencial.pdf` (5 a 8 páginas) os materiais já gerados: sumário comentado, quadro EDA × árvore, 3 resultados selecionados e 2 regras em linguagem gerencial. | Redator e revisor metodológico | A definir |
| **Prioridade 3** | Apresentação final (`09_apresentacao/`) | Estruturar os 10 slides em `apresentacao_final.pptx`, integrando os gráficos da EDA com as regras da árvore e os valores de Lift. | Apresentadores | A definir |
| **Técnica** | Correções SQL, Python e base (`03_sql/`, `04_python/`, `dados_tratados/`) | Salvar as versões corrigidas do SQL (`Modulo_3-SQL_DuckDB_corrigido.sql`) e do script de preparação em Python, reexecutando para gerar a base analítica completa e o dicionário ampliado. | Equipe de dados | A definir |

---

## 👤 Autor

* **Alexandre de Souza Barbosa** — Módulo 03 / Unidade 09 (PRF 2025).
````[cite: 59]
