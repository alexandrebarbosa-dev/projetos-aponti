# ✍️ Atividade 3: Reescrever Regras em Linguagem Gerencial — PRF 2025

![Storytelling Analítico](https://img.shields.io/badge/Storytelling-Anal%C3%ADtico-0078D4?style=for-the-badge)
![PRF 2025](https://img.shields.io/badge/Base-PRF%202025-217346?style=for-the-badge)
![Status](https://img.shields.io/badge/Entrega-Conclu%C3%ADda-brightgreen?style=for-the-badge)

* **Módulo:** Módulo 03 — Unidade 08 (Relatório e Storytelling Analítico)
* **Tema:** Acidentes em rodovias federais brasileiras — 2025 (taxa global de referência = `7,18%`)
* **Entregável:** `Atividade 3_ Reescrever regras em linguagem gerencial.docx`
* **Tempo estimado:** 35–40 minutos

Esta atividade traduz duas regras explicativas ranqueadas por **Lift** da Árvore de Decisão (Unidade 07) em **dois parágrafos gerenciais prontos para o relatório final**, combinando fidelidade numérica, explicação acessível de **Confiança**, **Lift** e **Cobertura**, leitura prudente (sem inferência causal indevida) e implicações práticas para gestão viária.

---

## 🎯 Objetivos, Instruções e Critério de Qualidade

1. Selecionar **duas regras ranqueadas por Lift**.
2. Verificar se atendem ao piso de **Cobertura mínima aceitável** (`>= 1%`).
3. Escrever a condição em formato **"se–então"**.
4. Explicar **Confiança**, **Lift** e **Cobertura** em linguagem simples.
5. Redigir uma **interpretação prudente** (associação vs. hipótese vs. causalidade).
6. Indicar uma **possível implicação prática**.

* **Produto esperado:** 2 parágrafos prontos para o relatório gerencial.
* **Critério de qualidade:** Clareza, fidelidade aos números e ausência de inferência causal indevida.

---

## 📊 Resumo das Regras Selecionadas

| Regra | Folha | Cobertura (Volume) | Fatais | Confiança | Lift (Teste) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **Regra 1** — Atropelamento de pedestre + fora do pleno dia + trecho rural | `11` | `1,22%` (`885`) | `409` | `46,2%` | **`6,43`** (`6,40`) |
| **Regra 2** — Colisão frontal + trecho rural + causa ≠ contramão + fora das `18h–20h` | `22` | `2,37%` (`1.722`) | `536` | `31,1%` | **`4,33`** (`4,13`) |

---

## 📝 Parágrafos Gerenciais Prontos para o Relatório

### Regra 1 — Atropelamento de pedestre em trecho rural e fora do pleno dia (Folha 11)

> **Se** um acidente for do tipo atropelamento de pedestre, ocorrer fora do pleno dia (noite, amanhecer ou anoitecer) e em trecho rural, **então** ele integra o grupo de maior risco relativo identificado pela árvore de decisão. Esse recorte atende ao piso mínimo de cobertura, reunindo **1,22%** de todos os acidentes da base (**885** ocorrências, sendo **409** fatais). Dentro desse grupo, a chance de haver pelo menos uma morte é de **46,2%** (*Confiança*), o que representa uma proporção **6,43 vezes** maior que a média nacional de 7,18% (*Lift*) — resultado estável quando verificado nos dados de teste (Lift de **6,40**). Sob uma leitura prudente, esse número indica uma forte associação estatística, e não uma prova de que o período ou o ambiente rural causem diretamente o óbito; fatores como baixa visibilidade, ausência de iluminação, velocidade praticada e maior distância até o atendimento médico são hipóteses plausíveis que não constam na base. Como implicação prática, esse padrão orienta a priorização de fiscalização, sinalização refletiva, iluminação e campanhas educativas voltadas a travessias seguras justamente em perímetros rurais nos horários de transição e noturnos.

---

### Regra 2 — Colisão frontal em trecho rural sem contramão registrada (Folha 22)

> **Se** um acidente for uma colisão frontal, ocorrer em trecho rural, não tiver a causa "transitar na contramão" registrada e acontecer fora da faixa das 18h às 20h, **então** ele compõe o segundo perfil mais crítico em risco relativo dentre as regras válidas. O recorte supera com folga a cobertura mínima exigida, abrangendo **2,37%** da base analisada (**1.722** ocorrências, das quais **536** resultaram em morte). Nesse cenário, **31,1%** dos acidentes são fatais (*Confiança*), uma taxa **4,33 vezes** superior à média global das rodovias federais (*Lift*), mantendo consistência no conjunto de teste (Lift de **4,13**). É necessário cautela metodológica na interpretação: trata-se de associação e não de causalidade; além disso, a causa do acidente é registrada após a apuração do fato e a exclusão da faixa das 18h–20h decorre de um corte matemático do algoritmo com pouco valor gerencial isolado. Na prática, o achado reforça a importância de monitorar colisões frontais fora do perímetro urbano de forma ampla — mesmo quando não classificadas como contramão —, avaliando intervenções de engenharia viária (como melhorias de traçado, faixas adicionais e dispositivos de redução de velocidade) em trechos rurais com histórico desse tipo de impacto.

---

## ⚠️ Checklist de Rigor Metodológico Aplicado

* [x] Ambas as regras superam o piso mínimo de cobertura (`1,22%` e `2,37%` ≥ `1%`) e mantêm estabilidade no conjunto de teste (`6,40` e `4,13`).
* [x] As métricas técnicas (*Cobertura*, *Confiança* e *Lift*) foram traduzidas para linguagem direta, sem jargões opacos.
* [x] Limitações específicas foram registradas — incluindo variáveis não medidas (visibilidade, velocidade, iluminação, socorro), natureza *ex-post* de `causa_acidente` e baixo valor gerencial do corte algorítmico `fora das 18h–20h`.
* [x] Nenhuma afirmação causal indevida foi utilizada.

---

## 👤 Autor

* **Alexandre de Souza Barbosa** — Módulo 03 / Unidade 08 (PRF 2025).
````[cite: 58]
