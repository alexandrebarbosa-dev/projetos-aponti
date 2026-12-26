# 💬 Atividade 1: Converter Resultados em Mensagens Analíticas — PRF 2025

![Storytelling Analítico](https://img.shields.io/badge/Storytelling-Anal%C3%ADtico-0078D4?style=for-the-badge)
![PRF 2025](https://img.shields.io/badge/Base-PRF%202025-217346?style=for-the-badge)
![Status](https://img.shields.io/badge/Entrega-Conclu%C3%ADda-brightgreen?style=for-the-badge)

* **Módulo:** Módulo 03 — Unidade 08 (Relatório e Storytelling Analítico)
* **Tema:** Acidentes em rodovias federais brasileiras — 2025 (`72.529` acidentes; `5.210` fatais; taxa global = `7,18%`)
* **Entregável:** `Módulo 3 - Unidade 8 - Atividade 1.docx`
* **Tempo estimado:** 25–30 minutos

Esta atividade marca o início do **Módulo 03** e tem como objetivo transformar números e métricas técnicas produzidos na EDA, no Dashboard e na Árvore de Decisão em **comunicação gerencial clara, aderente à evidência e metodologicamente honesta** — sem afirmações indevidas de causalidade.

---

## 🎯 Instruções e Critério de Qualidade

1. Selecionar **3 resultados** produzidos nos módulos anteriores.
2. Registrar o **número ou evidência observada**.
3. Escrever uma **interpretação em linguagem simples**.
4. Adicionar uma **ressalva metodológica** explícita.
5. Formular uma **mensagem final consolidada** para o relatório.

* **Critério de qualidade:** Clareza, aderência à evidência, ausência de causalidade indevida e utilidade para decisão.

---

## 📊 Os 3 Resultados Convertidos em Mensagens Analíticas

### 1. Atropelamento de pedestre em trecho rural e fora do pleno dia
* **Evidência observada:** Na EDA, o atropelamento de pedestre soma `3.057` ocorrências com `29,5%` de fatalidade (Lift `4,11`). Combinado com trecho rural (`uso_solo ≠ SIM`) e fora do pleno dia (`fase_dia ≠ PLENO DIA`), a **Regra 1 (folha 11)** da árvore reúne `885` acidentes (`1,22%` da base) e `409` fatais — confiança de **`46,2%`** e Lift **`6,43`** (teste: `6,40`).
* **Interpretação em linguagem simples:** Quase metade dos atropelamentos de pedestres em rodovias rurais durante a noite, o amanhecer ou o anoitecer termina com pelo menos uma morte — uma proporção mais de seis vezes superior à média nacional.
* **Ressalva metodológica:** Os dados mostram associação estatística, não causalidade. Visibilidade reduzida, falta de iluminação, velocidade praticada e distância até o socorro são hipóteses plausíveis não medidas na base. Além disso, *"fora do pleno dia"* agrupa noite, amanhecer e anoitecer no mesmo recorte.

---

### 2. Colisão frontal em trecho rural (com e sem contramão registrada)
* **Evidência observada:** Na EDA, a colisão frontal soma `4.739` ocorrências com `29,5%` de fatalidade (Lift `4,10`). Na árvore, sem a causa *transitar na contramão*, o trecho rural (**Regra 2, folha 22**) registra `1.722` casos e **`31,1%`** fatais (Lift `4,33`), contra `871` casos e **`12,6%`** fatais no trecho urbano (**Regra 4, folha 18**; Lift `1,76`). Com contramão registrada em trecho rural, a **Regra agregada A (folhas 25 + 26)** atinge Lift **`6,48`** (`38,5%` de fatalidade no cruzamento da EDA).
* **Interpretação em linguagem simples:** Mesmo sem contramão registrada, a colisão frontal fora do perímetro urbano apresenta mais que o dobro da proporção de mortes da área urbana. Quando há registro de trânsito na contramão em trecho rural, a gravidade relativa dispara ainda mais.
* **Ressalva metodológica:** Trata-se de associação, não relação causal direta. A variável `causa_acidente` é registrada após a apuração (*ex-post*), impedindo uso preditivo prévio ou prova mecânica. As folhas 25 e 26 ficaram abaixo de `1%` de cobertura e exigiram agregação no nó pai (`Regra A`); a exclusão `faixa_horaria ≠ 18H-20H` na Regra 2 é um corte estatístico com baixo valor prático para gestão.

---

### 3. Dissociação entre volume e risco em pista simples rural (efeito de confusão)
* **Evidência observada:** Na EDA, pista simples apresenta `9,9%` de fatalidade (Lift `1,37`) e trecho rural `9,1%` (Lift `1,27`). Contudo, a **Regra 5 (folha 8)** — que isola `uso_solo = NÃO` (rural) + `tipo_pista = SIMPLES` excluindo colisões frontais e atropelamentos — concentra `20.092` registros (`27,70%` da base) com **`7,3%`** de fatalidade e Lift **`1,01`** (teste: `1,02`).
* **Interpretação em linguagem simples:** Embora rodovias rurais de pista simples concentrem grande volume de acidentes, elas não apresentam letalidade elevada para todos os tipos de ocorrência. Retirados atropelamentos e colisões frontais, os demais acidentes nesse tipo de pista têm proporção de mortes praticamente igual à média nacional.
* **Ressalva metodológica:** Frequência não equivale a risco relativo. O achado alerta contra tratar a pista simples como causa isolada de alta fatalidade em qualquer sinistro, sustentando a hipótese de atuar como ambiente propício a colisões frontais, e não como fator letal uniforme. A base também não contém dados de fluxo de veículos (exposição ao risco).

---

## 🎯 Mensagem Final para o Relatório

> Nas rodovias federais brasileiras em 2025, a gravidade relativa dos acidentes não acompanha os maiores volumes de ocorrências: enquanto a maior parte dos registros se concentra em horários de pico, colisões traseiras e trechos de grande circulação, as maiores proporções de morte estão fortemente associadas a **atropelamentos de pedestres** e **colisões frontais**, especialmente em **trechos rurais** e **fora do pleno dia**.
>
> Para decisões mais eficazes de segurança viária, o foco não deve recair apenas sobre *"onde ocorrem mais acidentes"* ou sobre rodovias de pista simples de forma indiscriminada, mas sobre a **priorização de trechos e faixas horárias que combinam esses tipos de impacto mais severos com contextos rurais e de baixa luminosidade**.
>
> Todas as evidências apresentadas expressam **associações estatísticas** — explicações como velocidade, visibilidade ou tempo de socorro permanecem como **hipóteses** que exigem dados adicionais de exposição e fiscalização antes de qualquer conclusão causal.

---

## 👤 Autor

* **Alexandre de Souza Barbosa** — Módulo 03 / Unidade 08 (PRF 2025).
