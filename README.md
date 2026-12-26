# 🛣️ Projeto PRF 2025: Análise de Acidentes nas Rodovias Federais Brasileiras

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge)
![SQL](https://img.shields.io/badge/SQL%20(DuckDB)-4479A1?style=for-the-badge)
![Power BI](https://img.shields.io/badge/Power%20BI-F2C811?style=for-the-badge)
![Scikit-Learn](https://img.shields.io/badge/Scikit--Learn-F7931E?style=for-the-badge)
![CRISP-DM](https://img.shields.io/badge/Metodologia-CRISP--DM-217346?style=for-the-badge)
![Status](https://img.shields.io/badge/Status-Conclu%C3%ADdo-brightgreen?style=for-the-badge)

Este repositório consolida o projeto completo **Acidentes nas Rodovias Federais do Brasil — 2025**, desenvolvido ao longo dos **Módulos 01, 02 e 03 (Unidades 01 a 09)** da trilha de **Data Analytics com Dados Abertos da Polícia Rodoviária Federal (PRF)**, seguindo o framework **CRISP-DM**.

O projeto percorre todo o ciclo analítico — do planejamento estratégico, exploração em Excel/SQL e preparação de dados em Python até a Análise Exploratória (EDA), Dashboard interativo em Power BI, Modelagem Explicável com Árvore de Decisão (*Lift* e *Cobertura*), Storytelling Gerencial, Auditoria de *Data Leakage* e Defesa Executiva.

---

## 🎯 Problema Central e Baseline Global (PRF 2025)

> **"Quais fatores estão associados a acidentes com vítimas fatais nas rodovias federais brasileiras?"**

* **Base oficial:** Datatran — Polícia Rodoviária Federal (1º de janeiro a 31 de dezembro de 2025).
* **Variável-alvo (`acidente_fatal`):** Indicador binário (`1` quando `mortos >= 1`; `0` caso contrário).

| Indicador Global (Baseline 2025) | Valor |
| :--- | :---: |
| **Total de acidentes registrados** | `72.529` |
| **Acidentes fatais (`acidente_fatal = 1`)** | `5.210` |
| **Taxa global de acidentes fatais (régua de comparação)** | **`7,18%`** |
| **Total de pessoas mortas** | `6.043` |
| **Mortos por 100 acidentes** | `8,33%` |
| **Média de mortos por acidente fatal** | `1,16` |
| **Total de feridos** | `83.550` |
| **Vítimas totais (mortos + feridos)** | `89.593` |

---

## 📂 Arquitetura Geral do Repositório

```text
projeto-prf-2025/
├── modulo-01/                                                    # Planejamento, Exploração Inicial, SQL e Preparação de Dados
│   ├── unidade-01/ (01_plano_analitico/)                         # Plano analítico estratégico (9 blocos + matriz de perguntas)
│   ├── unidade-02/ (02_exploracao_excel/)                        # Exploração inicial e dashboard em Excel (dados_prf_BI.xlsx)
│   ├── unidade-03/ (03_sql/)                                     # Consultas SQL documentadas (DuckDB)
│   ├── unidade-04/ (04_python/ & dados_tratados/)                # Script de preparação Python, base analítica, modelável e dicionário
│   └── README.md
├── modulo-02/                                                    # EDA, Business Intelligence e Modelagem Explicável
│   ├── unidade-05/ (05_eda/)                                     # Relatorio_Analitico_EDA.docx e notebook EDA
│   ├── unidade-06/ (06_dashboard/)                               # Projeto-PRF-produto-final.pbix (9 páginas) e Medidas DAX
│   ├── unidade-07/ (07_arvore_regras/)                           # Atividade-1 a 5 (.ipynb) e Relatório EDA vs. Árvore (.docx)
│   └── README.md
├── modulo-03/                                                    # Storytelling Analítico, Auditoria Final e Defesa
│   ├── unidade-08/ (08_relatorio/)                               # Mensagens analíticas, sumário comentado e regras gerenciais
│   ├── unidade-09/ (09_apresentacao/)                            # Inventário, auditoria de leakage, R1–R4, pacote .zip e slides PDF
│   └── README.md
└── README.md                                                     # Documentação geral do Projeto PRF 2025
```

---

## 🗺️ Jornada Completa do Projeto (Módulos 01 a 03)

### 🧱 Módulo 01 — Fundamentos, Exploração Inicial e Preparação de Dados (Unidades 01 a 04)
* **Unidade 01 — Planejamento Estratégico:** Definição do problema de negócio, público-alvo, 9 blocos estruturantes e matriz de perguntas analíticas (`Planejamento_Estrategico_PRF_2025_Preenchido.docx`).
* **Unidade 02 — Exploração em Excel:** Levantamento inicial de indicadores, tabelas dinâmicas e visões preliminares (`dados_prf_BI.xlsx`).
* **Unidade 03 — Consultas SQL (DuckDB):** Consultas reprodutíveis validando contagens globais, rankings e a taxa fatal de `7,18%` (`Modulo_3-SQL_DuckDB_corrigido.sql`).
* **Unidade 04 — Preparação de Dados em Python:** Limpeza da base oficial (`0` duplicidades, padronização textual, tratamento de nulos como `IGNORADO`, leitura correta com `decimal=","` eliminando `26.675` nulos em `km`), criação de `acidente_fatal`, `faixa_horaria`, `br_formatada` e `tracado_principal`, gerando a **Base Analítica** (`72.529 × 39`) e a **Base Modelável** (`72.529 × 14`).

---

### 📊 Módulo 02 — Análise Exploratória, Visualização em BI e Modelagem Explicável (Unidades 05 a 07)
* **Unidade 05 — Análise Exploratória de Dados (EDA):** Diagnóstico estatístico completo (`Relatorio_Analitico_EDA.docx`), evidenciando a dissociação entre volume absoluto e gravidade relativa em recortes territoriais (UF/Região/BR), temporais (mês/dia/hora/fase do dia), ambientais, estruturais e bivariados.
* **Unidade 06 — Dashboard Interativo e Navegável (Power BI):** Modelagem dimensional em esquema estrela (`fAcidentes` + dimensões `d*` + `Medidas PRF`), medidas DAX validadas e entrega do painel **`Projeto-PRF-produto-final.pbix`** com **9 páginas interativas**, segmentadores, filtros hierárquicos e mapa coroplético do Brasil.
* **Unidade 07 — Árvore de Decisão Explicável, Lift e Cobertura:** Auditoria contra *data leakage*, codificação *One-Hot* (`204` colunas), divisão estratificada 70/30, treinamento da árvore **`v3`** (`max_depth=4`, `min_samples_leaf=300`, `class_weight="balanced"`, `14` folhas), avaliação no teste (desmontando a armadilha da acurácia), extração de regras por *Cobertura*, *Confiança* e *Lift*, e confronto sistemático no **`Relatório Analítico_ EDA vs. Árvore de Decisão (PRF 2025).docx`**.

---

### 🚀 Módulo 03 — Storytelling Analítico, Auditoria e Entrega Final (Unidades 08 e 09)
* **Unidade 08 — Relatório e Storytelling Analítico:** Conversão de 3 resultados-chave em mensagens executivas com ressalvas metodológicas, montagem do esqueleto do relatório gerencial (6 seções) e tradução de regras da árvore para parágrafos gerenciais prontos para decisão.
* **Unidade 09 — Projeto Prático Final (Auditoria, Pacote e Defesa):**
  * **Inventário (`AP1`):** Auditoria dos 13 artefatos essenciais ao longo do CRISP-DM (`Checklist_Inventario_PRF_2025.docx`).
  * **Auditoria das Bases (`AP2`):** Script automatizado (`auditoria_bases_prf_2025.py`) e prova empírica de *data leakage* no teste (`AUC = 0,742` na base correta vs. `1,000` com `classificacao_acidente`), confirmando a exclusão das **11 variáveis proibidas**.
  * **Revisão das Regras (`AP3`):** Consolidação das 14 folhas em **4 regras priorizadas não sobrepostas (`R1` a `R4`)** com IC 95% de Wilson (`regras_priorizadas.xlsx`).
  * **Fechamento e Pacote (`AP4`):** Reconciliação de 7 recortes de referência do Power BI, checklist final de 12 itens e empacotamento do **Projeto Final Completo Compactado (`.zip`)**.
  * **Defesa Executiva (`AP5`):** Apresentação ilustrativa de 10 slides (~10 min) em **`apresentacao_prf_2025.pdf`** seguindo a ordem *problema → dados → método → achados → recomendações → limites*.

---

## 💡 Principais Achados e Regras Priorizadas (`R1` a `R4`)

1. **Dissociação entre volume e gravidade:** Os recortes com mais acidentes (*Colisão traseira* `4,31%`, horários de pico `7h`/`18h`, *Pleno dia* `5,07%`, MG `6,76%`, BR-101 `5,24%`) não coincidem com os de maior letalidade relativa (*Atropelamento de Pedestre* `29,51%`, *Colisão frontal* `29,46%`, madrugada `2h–5h` acima de `12%`, MA `18,70%`, BR-423 `21,86%`).
2. **Efeito de confusão em pista simples rural:** Ao excluir colisões frontais e atropelamentos, os demais acidentes em rodovia rural de pista simples (`20.092` registros; `27,70%` da base) caem para **`7,3%` de fatalidade (Lift `1,01`)** — praticamente na média nacional.
3. **Concentração do risco nas 4 regras priorizadas:** Juntas, **`R1` a `R4`** representam apenas **`7,41%` dos acidentes (`5.377`)**, mas concentram **`36,7%` de todos os acidentes fatais (`1.910`)** registrados em 2025:

| # | Regra (`SE ... ENTÃO proporção fatal alta`) | Registros | Fatais | Cobertura | Confiança (IC 95%) | Lift | Lift Teste | % dos Fatais |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **R1** | Colisão frontal E trecho rural E transitar na contramão | `1.117` | `520` | `1,54%` | `46,6%` (`43,6–49,5`) | `6,48` | `6,43` | `10,0%` |
| **R2** | Atropelamento de pedestre E fora do pleno dia E trecho rural | `885` | `409` | `1,22%` | `46,2%` (`43,0–49,5`) | `6,43` | `6,40` | `7,9%` |
| **R3** | Colisão frontal E trecho rural E outra causa registrada | `2.242` | `660` | `3,09%` | `29,4%` (`27,6–31,4`) | `4,10` | `3,90` | `12,7%` |
| **R4** | Atropelamento de pedestre E fora do pleno dia E trecho urbano | `1.133` | `321` | `1,56%` | `28,3%` (`25,8–31,0`) | `3,94` | `4,03` | `6,2%` |
| **—** | **Conjunto das 4 regras** | **`5.377`** | **`1.910`** | **`7,41%`** | **`35,5%`** | **`4,95`** | **`4,86`** | **`36,7%`** |

---

## ⚙️ Reprodutibilidade e Validação

1. **Preparação e Auditoria:** Execute o script de preparação do Módulo 01 (com `sep=";"`, `encoding="latin-1"` e `decimal=","`) e valide as bases com `python auditoria_bases_prf_2025.py`.
2. **Modelagem Explicável:** Execute os notebooks `Atividade-1.ipynb` a `Atividade-5.ipynb` (Módulo 02 / Unidade 07) com `random_state = 42`.
3. **Dashboard Power BI:** Abra `Projeto-PRF-produto-final.pbix` no Power BI Desktop e confira os totais globais (`72.529` acidentes; `5.210` fatais; `7,18%`).

---

## ⚠️ Limitações e Rigor Metodológico

* **Associação não é causalidade:** Todos os achados expressam associações estatísticas nos acidentes registrados pela PRF em 2025. Explicações como velocidade praticada, visibilidade real, iluminação, fadiga e tempo de socorro permanecem como **hipóteses** não medidas na base.
* **Ausência de denominador de exposição:** A base não informa fluxo de veículos (VDM) nem extensão percorrida por trecho, impedindo o cálculo de risco por veículo-km.
* **Variáveis *ex-post*:** Campos como `causa_acidente` são atribuídos após a apuração da ocorrência e exigem cautela gerencial.

---

## 👤 Autor

* **Alexandre de Souza Barbosa** — Projeto desenvolvido na trilha de Data Analytics (PRF 2025) para a **Aponti**.
