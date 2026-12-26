# 📊 Módulo 02: Análise Exploratória, Visualização em BI e Modelagem Explicável — PRF 2025

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge)
![Power BI](https://img.shields.io/badge/Power%20BI-F2C811?style=for-the-badge)
![Scikit-Learn](https://img.shields.io/badge/Scikit--Learn-F7931E?style=for-the-badge)
![DAX](https://img.shields.io/badge/DAX-0078D4?style=for-the-badge)
![Status](https://img.shields.io/badge/Status-Conclu%C3%ADdo-brightgreen?style=for-the-badge)

Este repositório consolida o **Módulo 02** do projeto **Acidentes nas Rodovias Federais do Brasil — 2025**, integrando as **Unidades 05, 06 e 07** da trilha de Data Analytics com Dados Abertos da Polícia Rodoviária Federal (PRF).

O módulo percorre o ciclo analítico completo — da **Análise Exploratória de Dados (EDA)** à **comunicação visual interativa no Power BI** e à **modelagem explicável com Árvores de Decisão, Lift e Cobertura** — para responder com rigor técnico e clareza executiva ao problema central do projeto.

---

## 🎯 Problema Central e Baseline (PRF 2025)

> **"Quais fatores estão associados a acidentes com vítimas fatais nas rodovias federais brasileiras?"**

* **Base de dados:** Registros oficiais da Polícia Rodoviária Federal (1º de janeiro a 31 de dezembro de 2025).
* **Variável-alvo (`acidente_fatal`):** Indicador binário (`1` quando `mortos >= 1`; `0` caso contrário).

| Indicador Global (Baseline 2025) | Valor |
| :--- | :---: |
| **Total de acidentes analisados** | `72.529` |
| **Acidentes fatais (`acidente_fatal = 1`)** | `5.210` |
| **Taxa global de acidentes fatais (referência)** | **`7,18%`** |
| **Total de pessoas mortas** | `6.043` |
| **Mortos por 100 acidentes** | `8,33%` |
| **Média de mortos por acidente fatal** | `1,16` |
| **Total de feridos** | `83.550` |

---

## 📂 Estrutura do Módulo 02

```text
modulo-02/
├── unidade-05/                                                   # Análise Exploratória de Dados (EDA)
│   ├── Relatorio_Analitico_EDA.docx                              # Relatório completo de estatística descritiva, rankings, séries e cruzamentos
│   └── README.md
├── unidade-06/                                                   # Business Intelligence e Visualização (Power BI)
│   ├── Planejamento_Estrategico_Geral_PRF.docx.pdf               # Atividade 1: 9 blocos + Matriz de Perguntas Analíticas
│   ├── Medidas PRF - DAX.txt                                     # Atividade 3: Documentação das medidas DAX
│   ├── Projeto-PRF.pbix                                          # Versão intermediária (Atividades 2 a 5)
│   ├── Projeto-PRF-produto-final.pbix                            # Entrega final consolidada (9 páginas navegáveis)
│   └── README.md
├── unidade-07/                                                   # Árvore de Decisão Explicável, Lift e Cobertura
│   ├── atividade-01/Atividade-1.ipynb                            # Auditoria da base modelável e prevenção de data leakage
│   ├── atividade-02/Atividade-2.ipynb                            # One-Hot Encoding e treinamento da árvore explicável (v1, v2 e v3)
│   ├── atividade-03/Atividade-3.ipynb                            # Avaliação no teste, matriz de confusão e armadilha da acurácia
│   ├── atividade-04/Atividade-4.ipynb                            # Extração das 14 folhas, Cobertura, Confiança e Lift
│   ├── atividade-05/Atividade-5.ipynb                            # Confronto sistemático EDA vs. Regras da Árvore
│   ├── Relatório Analítico_ EDA vs. Árvore de Decisão (PRF 2025).docx # Entregável final consolidado da Unidade 07
│   └── README.md
└── README.md                                                     # Documentação geral do Módulo 02
```

---

## 🗺️ Jornada Analítica das Unidades

### 🔍 Unidade 05 — Análise Exploratória de Dados (EDA)
* **Foco:** Diagnosticar padrões de frequência (volume) e gravidade relativa (taxa fatal) na base da PRF 2025.
* **Entregável principal:** `Relatorio_Analitico_EDA.docx`
* **O que foi construído:**
  * Estatística descritiva evidenciando forte assimetria positiva nas variáveis quantitativas, o que definiu a diretriz de sempre exibir **volume absoluto + proporção fatal**.
  * Rankings por UF, Região, Tipo de Acidente, Causa e Rodovia (BR), além de séries temporais (mês, dia da semana e hora) e cruzamentos bivariados/contextuais (`fase_dia` × `tipo_pista`, `fase_dia` × `tipo_acidente`, `causa_acidente` × `tipo_acidente` e matriz de correlação).
  * Consolidação dos achados no formato estruturado *Achado → Evidência → Comparação com a taxa global → Hipótese → Limitação*.

---

### 📊 Unidade 06 — Dashboard Interativo e Navegável (Power BI)
* **Foco:** Transformar a análise exploratória em comunicação visual interativa, orientada à tomada de decisão.
* **Entregáveis principais:** `Planejamento_Estrategico_Geral_PRF.docx.pdf`, `Medidas PRF - DAX.txt` e `Projeto-PRF-produto-final.pbix`
* **O que foi construído (Atividades 1 a 6):**
  * **Planejamento Estratégico:** 9 blocos estruturantes e Matriz de 8 Perguntas Analíticas antes da abertura das ferramentas.
  * **ETL e Modelagem Dimensional:** Carga validada no Power Query com esquema estrela (`fAcidentes`, `dCalendario`, `dCausa`, `dCondicoes`, `dLocalidade`, `dRodovia`, `dTipo_acidente`, `dUnidade_PRF` e `Medidas PRF`), reconciliada com a EDA.
  * **Medidas DAX:** Criação e validação de `Total de Acidentes`, `Total de Acidentes Fatais`, `Total de Mortos`, `Taxa de Acidentes Fatais`, `Mortos por 100 acidentes`, `Média de mortos por acidente fatal`, `Total de Feridos` e `Feridos Graves`.
  * **Painel Final (9 páginas):** `Visão Geral`, `Acidentes Fatais`, `Distribuição Geográfica`, `Distribuição Temporal`, `Fatores associados: causas e tipos`, `Fatores associados à gravidade`, `Relação com acidente fatal`, `Segmentos Críticos` (com coluna calculada `Faixa KM`) e `Hipóteses`, totalmente navegável com segmentadores, filtros hierárquicos e interações cruzadas.

---

### 🌳 Unidade 07 — Árvore de Decisão Explicável, Lift e Cobertura
* **Foco:** Utilizar árvores de decisão rasas como instrumento analítico para descobrir combinações multivariadas de fatores associados à fatalidade.
* **Entregáveis principais:** Notebooks `Atividade-1.ipynb` a `Atividade-5.ipynb` e `Relatório Analítico_ EDA vs. Árvore de Decisão (PRF 2025).docx`
* **O que foi construído (Atividades 1 a 5):**
  * **Auditoria contra *Data Leakage*:** Remoção comprovada de variáveis de desfecho (`mortos`, `feridos`, `pessoas`, `classificacao_acidente`), preservando **13 variáveis explicativas** em `X` com trava automática (`assert`).
  * **Treinamento e Avaliação:** Codificação *One-Hot* (`204` colunas), divisão estratificada (70/30), seleção da árvore **`v3`** (`max_depth=4`, `min_samples_leaf=300`, `class_weight="balanced"`, `14` folhas) e avaliação no conjunto de teste desmontando a armadilha da acurácia.
  * **Extração e Confronto com a EDA:** Cálculo de **Cobertura**, **Confiança** e **Lift** (com piso de cobertura ≥ `1%` e validação de estabilidade no teste), culminando no quadro comparativo entre achados isolados da EDA e regras combinadas da árvore.

---

## 💡 Síntese dos Principais Achados do Módulo

1. **Dissociação entre volume e gravidade:** Os recortes com mais ocorrências (ex.: *Colisão traseira*, horários de pico `7h`/`18h`, *Pleno dia*, BR-101/BR-116, Sudeste/Sul) não são os mais letais. A fatalidade dispara na madrugada (`2h–5h`), em rodovias de pista simples, em áreas rurais e em estados do Norte/Nordeste.
2. **Convergência robusta (EDA + BI + Árvore):** *Atropelamento de Pedestre* (`29,5%`; Lift `4,11`) e *Colisão Frontal* (`29,5%`; Lift `4,10`) dominam a gravidade relativa (`81,4%` da importância na árvore), potencializados pelo ambiente rural e por períodos fora do pleno dia.
3. **Combinações críticas descobertas pela árvore:**
   * **Regra 1:** Atropelamento de pedestre + fora do pleno dia + trecho rural → **`46,2%` fatais | Lift `6,43`** (`1,22%` da base).
   * **Regra A (agregada):** Colisão frontal + trecho rural + causa *transitar na contramão* → **`46,6%` fatais | Lift `6,48`** (`1,54%` da base).
   * **Regra 2:** Colisão frontal + trecho rural (causa ≠ contramão, fora das `18h–20h`) → **`31,1%` fatais | Lift `4,33`** (`2,37%` da base).
4. **Efeito de confusão revelado (Regra 5):** Embora pista simples (`9,9%`) e trecho rural (`9,1%`) pareçam riscos generalizados na EDA, ao excluir colisões frontais e atropelamentos, os demais acidentes em rodovia rural de pista simples (`27,7%` de toda a base) caem para **`7,3%` de fatalidade (Lift `1,01`)** — praticamente na média nacional.

---

## ⚠️ Limitações Metodológicas Transversais

* **Associação não é causalidade:** Todas as métricas da EDA, do Power BI e da Árvore de Decisão expressam associações estatísticas; fatores como velocidade praticada, visibilidade real, fadiga e tempo de socorro permanecem como **hipóteses** não medidas na base.
* **Ausência de denominador de exposição:** A base da PRF não contém fluxo de veículos (VDM) nem extensão percorrida por trecho, impedindo o cálculo de risco por veículo-km.
* **Variáveis *ex-post*:** Campos como `causa_acidente` são registrados após a apuração da ocorrência e exigem cautela interpretativa.

---

## 🚀 Continuidade do Projeto

As entregas do **Módulo 02** alimentam diretamente as etapas finais da trilha:
* **Módulo 08 — Relatório e Storytelling Analítico:** Síntese executiva orientada à decisão.
* **Módulo 09 — Projeto Prático Final:** Integração final e apresentação dos resultados.

---

## 👤 Autor

* **Alexandre de Souza Barbosa** — Projeto desenvolvido na trilha de Data Analytics (PRF 2025) para a **Aponti**.
