# 🚀 Módulo 03: Storytelling Analítico, Auditoria e Entrega Final — PRF 2025

![Storytelling Analítico](https://img.shields.io/badge/Storytelling-Anal%C3%ADtico-0078D4?style=for-the-badge)
![CRISP-DM](https://img.shields.io/badge/Metodologia-CRISP--DM-217346?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge)
![Power BI](https://img.shields.io/badge/Power%20BI-F2C811?style=for-the-badge)
![Status](https://img.shields.io/badge/Status-Conclu%C3%ADdo-brightgreen?style=for-the-badge)

Este diretório consolida o **Módulo 03** do projeto **Acidentes nas Rodovias Federais do Brasil — 2025**, integrando as **Unidades 08 e 09** da trilha de Data Analytics com Dados Abertos da Polícia Rodoviária Federal (PRF).

Enquanto o Módulo 02 concentrou a produção técnica (EDA, Dashboard em Power BI e Árvore de Decisão), o **Módulo 03** transforma essas evidências em **comunicação gerencial rigorosa**, executa a **auditoria final de integridade e *data leakage***, prioriza as **regras explicáveis definitivas** e entrega o **pacote final reprodutível (`.zip`)** e a **apresentação executiva de defesa**.

---

## 🎯 Problema Central e Baseline (PRF 2025)

> **"Quais fatores estão associados a acidentes com vítimas fatais nas rodovias federais brasileiras?"**

| Indicador Global (Baseline 2025) | Valor |
| :--- | :---: |
| **Total de acidentes registrados** | `72.529` |
| **Acidentes fatais (`acidente_fatal = 1`)** | `5.210` |
| **Taxa global de acidentes fatais (régua de comparação)** | **`7,18%`** |
| **Total de pessoas mortas** | `6.043` |
| **Vítimas totais (mortos + feridos)** | `89.593` |

---

## 📂 Estrutura do Módulo 03

```text
modulo-03/
├── unidade-08/                                                   # Relatório e Storytelling Analítico
│   ├── atividade-01/
│   │   ├── Módulo 3 - Unidade 8 - Atividade 1.docx               # 3 resultados em mensagens analíticas + mensagem final
│   │   └── README.md
│   ├── atividade-02/
│   │   ├── Sumário Comentado do Relatório PRF 2025.docx          # Esqueleto do relatório gerencial (6 seções)
│   │   └── README.md
│   ├── atividade-03/
│   │   ├── Atividade 3_ Reescrever regras em linguagem gerencial.docx # 2 parágrafos gerenciais (Regras 1 e 2)
│   │   └── README.md
│   └── README.md
├── unidade-09/                                                   # Projeto Prático Final (Auditoria, Pacote e Defesa)
│   ├── atividade-01/
│   │   ├── Checklist_Inventario_PRF_2025.docx                    # Inventário e auditoria dos 13 artefatos (CRISP-DM)
│   │   └── README.md
│   ├── atividade-02/
│   │   ├── M9_AP2_Auditoria_das_Bases_PRF_2025.docx              # Quadro de verificação e prova empírica de data leakage
│   │   ├── auditoria_bases_prf_2025.py                           # Script automatizado de validação (assert)
│   │   ├── Script_de_Validação_PRF_2025.ipynb                    # Notebook de verificação interativa (Colab)
│   │   └── README.md
│   ├── atividade-03/
│   │   ├── M9_AP3_Revisao_das_Regras_PRF_2025.docx               # Revisão das 14 folhas e consolidação de R1 a R4
│   │   ├── regras_priorizadas.xlsx                               # Planilha em 3 abas (R1–R4, gestão e auditoria)
│   │   └── README.md
│   ├── atividade-04/
│   │   ├── M9_AP4_Guia_Fechamento_e_Apresentacao_PRF_2025.docx   # Guia de fechamento, checklist (12 itens) e validação BI
│   │   ├── Projeto_Final_PRF_2025.zip                            # Pacote final completo compactado e reprodutível
│   │   └── README.md
│   ├── atividade-05/
│   │   ├── apresentacao_prf_2025.pdf                             # Apresentação executiva de defesa (10 slides · ~10 min)
│   │   └── README.md
│   └── README.md
└── README.md                                                     # Documentação geral do Módulo 03
```

---

## 🗺️ Jornada das Unidades

### 📖 Unidade 08 — Relatório e Storytelling Analítico
* **Foco:** Converter evidências estatísticas em comunicação gerencial clara, coerente e livre de inferências causais indevidas.
* **O que foi entregue (Atividades 1 a 3):**
  1. **Mensagens analíticas (`Atividade 1`):** Conversão de 3 resultados-chave (atropelamento rural fora do pleno dia, colisão frontal rural com/sem contramão e efeito de confusão em pista simples rural) em linguagem direta, com ressalvas metodológicas explícitas e mensagem final consolidada.
  2. **Esqueleto do relatório (`Atividade 2`):** Sumário comentado em **6 seções** (*Sumário Executivo*, *Contexto e Metodologia*, *Panorama da EDA*, *Regras da Árvore*, *Convergências e Divergências* e *Limitações e Recomendações*), vinculando cada bloco aos seus KPIs, gráficos, tabelas e mensagens centrais.
  3. **Tradução gerencial de regras (`Atividade 3`):** Redação de 2 parágrafos prontos para o relatório executivo traduzindo *Cobertura*, *Confiança* e *Lift* das Regras 1 e 2 em implicações práticas de segurança viária.

---

### 🏁 Unidade 09 — Projeto Prático Final (Auditoria, Empacotamento e Defesa)
* **Foco:** Auditar ponta a ponta a reprodutibilidade do repositório `projeto_prf_2025_grupo01/`, consolidar o pacote final e estruturar a defesa técnica perante a banca.
* **O que foi entregue (Atividades 1 a 5):**
  1. **Inventário de artefatos (`AP1`):** Auditoria dos **13 artefatos essenciais** ao longo das 6 fases do CRISP-DM e plano de ação priorizado para fechamento das pendências.
  2. **Auditoria das bases (`AP2`):** Validação automatizada (`auditoria_bases_prf_2025.py`) entre a base analítica (`72.529 × 39`) e a modelável (`72.529 × 14`), corrigindo a leitura decimal em `km` (`0` nulos), excluindo as **11 variáveis proibidas** e demonstrando empiricamente o *data leakage* no teste (`AUC = 0,742` na base correta vs. `1,000` com `classificacao_acidente`).
  3. **Revisão das regras explicáveis (`AP3`):** Auditoria das 14 folhas originais da árvore (`max_depth=4`, `balanced`, `random_state=42`) e consolidação de **4 regras priorizadas não sobrepostas (`R1` a `R4`)** com critérios prévios (`Cobertura >= 1%`, `Lift >= 3`, estabilidade no teste e IC 95% de Wilson).
  4. **Fechamento e pacote compactado (`AP4`):** Cronograma de fechamento (90 min), checklist final de 12 itens com prova objetiva, tabela de validação de 7 recortes do dashboard em Power BI e geração do **Projeto Final Completo Compactado (`.zip`)**.
  5. **Apresentação executiva de defesa (`AP5`):** Deck ilustrativo de **10 slides (~10 minutos)** (`apresentacao_prf_2025.pdf`) seguindo a narrativa *problema → dados → método → achados → recomendações → limites*, acompanhado de respostas estruturadas para perguntas prováveis da banca.

---

## 💡 Síntese Executiva Final (4 Regras Priorizadas)

As **4 regras priorizadas (`R1` a `R4`)** sintetizam o achado central do projeto: juntas, representam apenas **`7,41%` de todos os acidentes (`5.377`)**, mas concentram **`36,7%` de todos os acidentes fatais (`1.910`)** registrados pela PRF em 2025 (Confiança conjunta de `35,5%` e Lift de `4,95` | `4,86` no teste).

| # | Regra (`SE ... ENTÃO proporção fatal alta`) | Registros | Fatais | Cobertura | Confiança (IC 95%) | Lift | Lift Teste | % dos Fatais |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **R1** | Colisão frontal E trecho rural E transitar na contramão | `1.117` | `520` | `1,54%` | `46,6%` (`43,6–49,5`) | `6,48` | `6,43` | `10,0%` |
| **R2** | Atropelamento de pedestre E fora do pleno dia E trecho rural | `885` | `409` | `1,22%` | `46,2%` (`43,0–49,5`) | `6,43` | `6,40` | `7,9%` |
| **R3** | Colisão frontal E trecho rural E outra causa registrada | `2.242` | `660` | `3,09%` | `29,4%` (`27,6–31,4`) | `4,10` | `3,90` | `12,7%` |
| **R4** | Atropelamento de pedestre E fora do pleno dia E trecho urbano | `1.133` | `321` | `1,56%` | `28,3%` (`25,8–31,0`) | `3,94` | `4,03` | `6,2%` |
| **—** | **Conjunto das 4 regras** | **`5.377`** | **`1.910`** | **`7,41%`** | **`35,5%`** | **`4,95`** | **`4,86`** | **`36,7%`** |

---

## ⚠️ Diretrizes de Rigor Metodológico

* **Associação não é causalidade:** Todos os resultados do projeto expressam associações estatísticas nos acidentes registrados em 2025; explicações como velocidade praticada, iluminação real, fadiga e tempo de socorro permanecem como **hipóteses** não medidas na base.
* **Ausência de denominador de exposição:** A base da PRF não contém volume de tráfego (fluxo de veículos por trecho), impedindo medir risco por quilômetro percorrido ou afirmar que um estado/rodovia é absolutamente mais perigoso.
* **Cautela com variáveis *ex-post*:** Campos como `causa_acidente` são atribuídos após a apuração do sinistro e não devem ser tratados como preditores prévios.

---

## 👤 Autor

* **Alexandre de Souza Barbosa** — Módulo 03 (Unidades 08 e 09) — Projeto Prático Final PRF 2025.
````[cite: 35, 36, 37, 38, 40, 41, 42, 43]
