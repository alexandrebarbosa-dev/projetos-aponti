# 📖 Unidade 08: Relatório e Storytelling Analítico — PRF 2025

![Storytelling Analítico](https://img.shields.io/badge/Storytelling-Anal%C3%ADtico-0078D4?style=for-the-badge)
![Módulo 03](https://img.shields.io/badge/M%C3%B3dulo-03-6C63FF?style=for-the-badge)
![PRF 2025](https://img.shields.io/badge/Base-PRF%202025-217346?style=for-the-badge)
![Status](https://img.shields.io/badge/Status-Conclu%C3%ADdo-brightgreen?style=for-the-badge)

* **Trilha:** Data Analytics com Dados Abertos da PRF — Módulo 03
* **Tema:** Acidentes em rodovias federais brasileiras — 2025 (`72.529` acidentes; `5.210` fatais; `6.043` mortos; taxa global = `7,18%`)
* **Foco:** Transformar achados técnicos da EDA, do Dashboard em Power BI e da Árvore de Decisão em comunicação gerencial clara, estruturada e metodologicamente honesta.

Esta pasta reúne as três entregas da **Unidade 08**, que preparam a narrativa executiva do projeto PRF 2025 antes da consolidação final na Unidade 09.

---

## 📂 Estrutura da Pasta (Entregas da Unidade 08)

```text
unidade-08/
├── atividade-01/
│   ├── Módulo 3 - Unidade 8 - Atividade 1.docx                   # Conversão de 3 resultados em mensagens analíticas
│   └── README.md
├── atividade-02/
│   ├── Sumário Comentado do Relatório PRF 2025.docx              # Esqueleto estrutural do relatório (6 seções)
│   └── README.md
├── atividade-03/
│   ├── Atividade 3_ Reescrever regras em linguagem gerencial.docx # 2 parágrafos gerenciais a partir de regras da árvore
│   └── README.md
└── README.md                                                     # Documentação geral da Unidade 08
```

---

## 🗺️ Resumo das Entregas

### 1. Atividade 1 — Converter Resultados em Mensagens Analíticas
* **Entregável:** `Módulo 3 - Unidade 8 - Atividade 1.docx`
* **Objetivo:** Traduzir números e métricas técnicas em mensagens gerenciais claras, acompanhadas de ressalvas metodológicas explícitas e sem causalidade indevida.
* **Principais resultados trabalhados:**
  1. **Atropelamento de pedestre rural fora do pleno dia (Regra 1, folha 11):** `885` acidentes (`1,22%` da base), `409` fatais, Confiança de `46,2%` e Lift `6,43` (teste: `6,40`).
  2. **Colisão frontal em trecho rural (Regra 2, folha 22 e Regra A, folhas 25 + 26):** Sem contramão registrada, o trecho rural (`31,1%`; Lift `4,33`) supera o dobro da taxa urbana (`12,6%`; Lift `1,76`); com contramão registrada, atinge Lift `6,48`.
  3. **Efeito de confusão em pista simples rural (Regra 5, folha 8):** Excluindo colisões frontais e atropelamentos, os demais acidentes em pista simples rural (`20.092` registros; `27,70%` da base) caem para `7,3%` de fatalidade (Lift `1,01`), reforçando que frequência não equivale a risco relativo.
* **Fechamento:** Formulação da **mensagem final consolidada** orientando a priorização de trechos e horários críticos de maior letalidade relativa, e não apenas de maior volume.

---

### 2. Atividade 2 — Montar o Esqueleto do Relatório
* **Entregável:** `Sumário Comentado do Relatório PRF 2025.docx`
* **Objetivo:** Estruturar a sequência lógica do relatório final antes da redação, vinculando cada seção a um objetivo, a evidências específicas (KPIs, gráficos, tabelas e regras) e a uma mensagem principal.
* **Estrutura definida (6 seções):**
  1. **Sumário Executivo:** Pergunta central, cartões de KPI (`72.529` / `5.210` / `6.043` / `7,18%`) e quadro-síntese volume vs. letalidade.
  2. **Contexto, Base de Dados e Metodologia:** Dicionário de variáveis, bloqueio de *data leakage* (`mortos`, `classificacao_acidente`), fluxograma de limpeza e parâmetros da árvore (`max_depth=4`, `min_samples_leaf=300`, `class_weight="balanced"`).
  3. **Panorama da EDA (Volume vs. Gravidade Relativa):** Comparativos por BR (BR-101 vs. BR-423), `tipo_acidente`, série horária, `fase_dia`, `uso_solo` e `tipo_pista`.
  4. **Regras da Árvore de Decisão:** Diagrama da árvore, tabela das 5 regras válidas (`cobertura >= 1%`) + Regra `A`, estabilidade no teste e destaque para a **Regra 1 (folha 11)**.
  5. **Convergências, Divergências e Efeito de Confusão (EDA × Árvore):** Quadro comparativo de 4 colunas, alerta da **Regra 5** e fatores fortes na EDA fora da árvore rasa (`UF`, `BR`, neblina e domingo).
  6. **Limitações, Hipóteses e Recomendações para Decisão:** Matriz em 3 colunas (*Associação* | *Hipótese* | *Causalidade*) e lista priorizada de dados complementares (fluxo, velocidade, iluminação e tempo de socorro).

---

### 3. Atividade 3 — Reescrever Regras em Linguagem Gerencial
* **Entregável:** `Atividade 3_ Reescrever regras em linguagem gerencial.docx`
* **Objetivo:** Transformar duas regras ranqueadas por Lift (com cobertura mínima ≥ `1%`) em **dois parágrafos prontos para o relatório gerencial**, explicando *Cobertura*, *Confiança* e *Lift* em linguagem simples e apontando implicações práticas.
* **Regras traduzidas:**
  * **Regra 1 (Folha 11 — Atropelamento de pedestre rural fora do pleno dia):** Cobertura `1,22%` (`885` casos), Confiança `46,2%`, Lift `6,43` (teste: `6,40`). Implicação prática: priorização de fiscalização, sinalização refletiva, iluminação e travessias seguras em perímetros rurais nos horários noturnos e de transição.
  * **Regra 2 (Folha 22 — Colisão frontal rural sem contramão registrada, fora das `18h–20h`):** Cobertura `2,37%` (`1.722` casos), Confiança `31,1%`, Lift `4,33` (teste: `4,13`). Implicação prática: monitoramento amplo de colisões frontais fora do perímetro urbano e avaliação de intervenções de engenharia viária (traçado, faixas adicionais e redutores de velocidade).

---

## ⚠️ Diretrizes de Rigor Aplicadas na Unidade

* **Associação não é causalidade:** Toda a comunicação distingue explicitamente o que os dados provam (associação estatística) das explicações plausíveis ainda não medidas (hipóteses como velocidade, visibilidade e tempo de socorro).
* **Transparência metodológica:** Registro claro dos limites da base (ausência de volume de tráfego/exposição), da natureza *ex-post* de `causa_acidente` e de cortes puramente algorítmicos (como `faixa_horaria ≠ 18H-20H`).
* **Fidelidade numérica:** Todos os números mantêm consistência integral com a EDA (Unidade 05), o Dashboard em Power BI (Unidade 06) e a Árvore de Decisão (Unidade 07).

---

## 🚀 Próximo Passo

* **Unidade 09 — Projeto Prático Final:** Consolidação do relatório executivo completo e integração final de todas as entregas da trilha PRF 2025.

---

## 👤 Autor

* **Alexandre de Souza Barbosa** — Módulo 03 / Unidade 08 (PRF 2025).
````[cite: 56, 57, 58]
