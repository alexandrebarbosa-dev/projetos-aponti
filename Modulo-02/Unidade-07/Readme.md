# 🌳 Módulo 7: Árvore de Decisão Explicável, Lift e Cobertura — PRF 2025

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge)
![Scikit-Learn](https://img.shields.io/badge/Scikit--Learn-F7931E?style=for-the-badge)
![Pandas](https://img.shields.io/badge/Pandas-150458?style=for-the-badge)
![Status](https://img.shields.io/badge/Entrega-Notebook%20T%C3%A9cnico--Interpretativo-brightgreen?style=for-the-badge)

* **Trilha:** Data Analytics com Dados Abertos da PRF
* **Tema:** Acidentes em rodovias federais brasileiras — 2025
* **Entrega:** Notebook Técnico-Interpretativo (`.ipynb`)

Esta pasta documenta o desenvolvimento do **Módulo 7**, focado no uso de **Árvores de Decisão Explicáveis** combinadas com métricas de **Confiança**, **Lift** e **Cobertura** para aprofundar os achados da Análise Exploratória de Dados (EDA) e do Dashboard em Power BI.

---

## 🎯 Problema Central do Módulo

> **Pergunta analítica:** *"Quais fatores estão associados a acidentes com vítimas fatais em rodovias federais brasileiras?"*

### Variável-Alvo (`acidente_fatal`)
* `acidente_fatal = 1` quando `mortos >= 1`
* `acidente_fatal = 0` quando `mortos = 0`

* **Baseline global (PRF 2025):** `7,18%` de acidentes fatais (`5.210` ocorrências fatais em `72.529` registros).

> **Propósito analítico:** O objetivo deste módulo **não é construir uma caixa-preta preditiva**, mas utilizar a árvore de decisão como **instrumento analítico** para identificar e traduzir combinações de fatores (regras *SE → ENTÃO*) associadas à maior gravidade relativa.

---

## 📐 Conceitos-Chave Aplicados

Para transformar os nós folha da árvore em inteligência de negócio, cada regra extraída é avaliada por três métricas complementares:

| Métrica | O que mede | Papel na interpretação |
| :--- | :--- | :--- |
| **Confiança (Taxa Fatal do Nó)** | Proporção de acidentes fatais dentro daquele subgrupo específico. | Indica a gravidade relativa da combinação de fatores. |
| **Lift** | Razão entre a Confiança da regra e a taxa global (`7,18%`). | Mostra quantas vezes o risco relativo daquele cenário supera a média nacional (`Lift > 1`). |
| **Cobertura (Suporte)** | Percentual ou volume absoluto de acidentes que atendem à regra. | Garante relevância prática e evita conclusões baseadas em amostras minúsculas. |

---

## ✅ Checklist do Notebook Técnico-Interpretativo

* [ ] **Definição clara do escopo e da variável-alvo** (`acidente_fatal`), documentando a taxa global de referência (`7,18%`).
* [ ] **Prevenção de vazamento de dados (*data leakage*):** remoção rigorosa de variáveis que definem ou decorrem diretamente do óbito (como `mortos` e classificações de gravidade) antes do treinamento.
* [ ] **Preparação e codificação das variáveis explicativas** (temporais, territoriais, estruturais, climáticas, tipo e causa).
* [ ] **Treinamento de Árvore de Decisão rasa/explicável**, com hiperparâmetros controlados (`max_depth`, `min_samples_leaf`) para manter a legibilidade das regras.
* [ ] **Visualização da árvore** e extração tabular das regras no formato *SE → ENTÃO*.
* [ ] **Cálculo e ranqueamento por Confiança, Lift e Cobertura** (com filtro de cobertura mínima para estabilidade estatística).
* [ ] **Interpretação analítica e confronto com a EDA:** identificação de padrões confirmados, novas combinações descobertas e regras frágeis.
* [ ] **Registro explícito de limitações** (natureza associativa, ausência de denominador de fluxo/exposição e cautela gerencial).

---

## ⚠️ Erros Comuns a Evitar

* **Vazamento de dados (*Data Leakage*):** manter colunas como `mortos` ou `classificacao_acidente` entre as variáveis explicativas, gerando árvores artificialmente "perfeitas" e sem valor analítico.
* **Árvores profundas demais (*Overfitting*):** priorizar acurácia em vez de interpretabilidade, criando dezenas de ramos impossíveis de traduzir em regras claras.
* **Olhar apenas para o Lift:** destacar regras com Lift altíssimo, mas com cobertura minúscula (poucos registros), o que gera conclusões estatisticamente instáveis.
* **Confundir associação com causalidade:** tratar as regras da árvore como prova de causa e efeito, ignorando variáveis não observadas na base (como velocidade exata ou volume de tráfego).
* **Entregar apenas código sem interpretação:** deixar gráficos e tabelas soltos sem traduzir o que cada regra significa para o problema de segurança viária.

---

## 🚀 Próximos Passos na Trilha

A entrega deste módulo alimenta diretamente a narrativa final do projeto — **qualidade técnica e interpretativa são igualmente importantes**.

* **Módulo 8 — Relatório e storytelling analítico:** consolidação dos achados da EDA, do Dashboard e das regras da Árvore de Decisão em uma narrativa executiva clara e orientada à decisão.
* **Módulo 9 — Projeto prático final:** integração completa das entregas, documentação final do repositório e apresentação dos resultados.

---

## 👤 Autor

* **Alexandre de Souza Barbosa** — Projeto desenvolvido na trilha de Data Analytics (PRF 2025).
