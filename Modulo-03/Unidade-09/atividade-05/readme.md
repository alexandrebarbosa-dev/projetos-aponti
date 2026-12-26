# 🎤 Atividade 05: Apresentação de Defesa e Resultados — PRF 2025

![Módulo 03](https://img.shields.io/badge/M%C3%B3dulo-03-6C63FF?style=for-the-badge)
![Unidade 09](https://img.shields.io/badge/Unidade-09%20(AP5)-0078D4?style=for-the-badge)
![CRISP-DM](https://img.shields.io/badge/Metodologia-CRISP--DM-217346?style=for-the-badge)
![Status](https://img.shields.io/badge/Entrega-Apresenta%C3%A7%C3%A3o%20Executiva-brightgreen?style=for-the-badge)

* **Módulo:** Módulo 03 — Unidade 09 (Projeto Prático Final · Atividade 05)
* **Pasta de referência:** `09_apresentacao/`
* **Base de dados:** Datatran PRF 2025 (`72.529` acidentes; `5.210` fatais; `6.043` mortos — taxa global de `7,18%`)
* **Entregável:** `apresentacao_final.pptx` (10 slides · duração estimada de ~10 minutos)

Esta atividade corresponde à **apresentação executiva de defesa e resultados** do projeto **Acidentes nas Rodovias Federais do Brasil — 2025**. O deck sintetiza toda a jornada analítica — do problema de negócio às recomendações e limites metodológicos — seguindo rigorosamente a sequência narrativa: **problema → dados → método → achados → recomendações → limites**.

---

## 🎯 Estrutura e Roteiro da Apresentação (10 Slides · ~10 min)

| # | Slide | Mensagem-Chave e Visual | Fala Sugerida | Tempo |
| :---: | :--- | :--- | :--- | :---: |
| **1** | **Contexto e problema** | 1 em cada 14 acidentes registrados tem morte (`6.043` mortos). | *"Em 2025, a PRF registrou 72.529 acidentes. Queremos saber o que há em comum nos 5.210 que tiveram morte."* | `1 min` |
| **2** | **Dados utilizados** | Uma linha por acidente, ano completo de 2025. | *"São dados abertos da PRF. Cada linha é um acidente, sem repetição."* | `40 s` |
| **3** | **Metodologia CRISP-DM** | Seis fases, um artefato por fase. | *"Cada fase deixou um arquivo no pacote, e o README mostra onde."* | `40 s` |
| **4** | **Preparação e alvo** | Duas bases para dois usos (analítica e modelável sem *data leakage*). | *"Retiramos do modelo tudo o que já revela a resposta. Com a classificação do acidente, ele acertaria 100%, sem aprender nada."* | `1 min` |
| **5** | **Indicadores principais** | `7,18%` é a régua de todas as comparações. | *"Daqui em diante, comparamos cada grupo com 7,18%."* | `40 s` |
| **6** | **Análise bivariada** | Os acidentes mais comuns não são os que mais matam. | *"A colisão traseira lidera em volume, com 4,3% de casos fatais. A frontal e o atropelamento têm 29,5%."* | `1 min 30 s` |
| **7** | **Dashboard (Power BI)** | Volume e proporção lado a lado — demonstração prática com MG e MA. | *"Minas tem mais acidentes; o Maranhão, maior proporção fatal. São perguntas diferentes."* | `1 min 30 s` |
| **8** | **Árvore explicável** | A árvore mostra combinações de fatores (`max_depth=4`, `balanced`). | *"A primeira pergunta da árvore é se houve colisão frontal. Depois vêm atropelamento, trecho rural e período."* | `1 min` |
| **9** | **Lift e Cobertura** | 4 regras priorizadas (`R1` a `R4`): `7,4%` dos acidentes e `36,7%` dos fatais. | *"Quatro situações reúnem mais de um terço dos acidentes fatais."* | `1 min` |
| **10** | **Recomendações e limitações** | Começar por colisão frontal rural e atropelamento fora do pleno dia. | *"Recomendamos localizar esses trechos e avaliar medidas. Os dados mostram associação; faltam fluxo e velocidade para falar em causa."* | `1 min 30 s` |

---

## 📊 Números-Chave para a Demonstração ao Vivo (Slide 7)

Para garantir consistência durante a apresentação interativa do dashboard no Power BI:

| Recorte de Demonstração | Acidentes | % Fatal | Detalhe Complementar |
| :--- | :---: | :---: | :--- |
| **Brasil (Sem filtro)** | `72.529` | `7,18%` | `5.210` fatais · `6.043` mortos |
| **UF = MG** *(líder em volume)* | `9.570` | `6,76%` | `647` fatais |
| **UF = MA** *(líder em letalidade)* | `1.262` | `18,70%` | `236` fatais |
| **Tipo = Colisão frontal** | `4.739` | `29,46%` | `1.396` fatais |
| **Tipo = Atropelamento de pedestre** | `3.057` | `29,51%` | `902` fatais |
| **Fase do dia = Plena noite** | `24.781` | `10,18%` | `2.522` fatais |
| **Mês = maio** *(pico mensal de taxa)* | `6.096` | `8,27%` | `504` fatais |

---

## 🛡️ Defesa Técnica: Perguntas Prováveis da Banca

| Pergunta da Banca | Resposta Estruturada |
| :--- | :--- |
| **"Então a contramão causa a morte?"** | *"Os dados mostram associação: nesse grupo, 46,6% dos acidentes são fatais, contra 7,18% no geral. Para falar em causa seria preciso controlar velocidade, tipo de veículo e outros fatores."* |
| **"A precisão do modelo é de só 13%. Ele serve?"** | *"Não para prever um caso individual. Usamos a árvore para descrever grupos, e as proporções dos grupos se mantiveram no conjunto de teste."* |
| **"Por que não usaram o número de feridos?"** | *"Porque só é conhecido depois do acidente, junto com o número de mortos. Seria vazamento de informação."* |
| **"O Maranhão é o estado mais perigoso?"** | *"Tem a maior proporção de acidentes fatais entre os registrados. Para comparar perigo entre estados seria preciso o fluxo de veículos."* |
| **"Por que o mínimo de 1% de Cobertura?"** | *"É uma escolha nossa, feita antes do ranking. Corresponde a cerca de 725 acidentes e evita regras apoiadas em poucos casos."* |
| **"O que fariam com mais tempo?"** | *"Incluir o fluxo por trecho, comparar com 2024 e mapear os quilômetros onde as quatro situações se repetem."* |

---

## ✅ Critérios de Qualidade da Defesa

* [x] Duração controlada em ~10 minutos (após ensaios prévios), cobrindo todos os 10 slides.
* [x] Reconciliação total entre os números exibidos nos slides, no dashboard em Power BI e nos scripts Python/SQL.
* [x] Declaração explícita das limitações metodológicas (associação vs. causalidade e ausência de dados de fluxo/velocidade).
* [x] Conexão clara entre as 4 regras priorizadas (`R1` a `R4`) e recomendações práticas de segurança viária.

---

## 👤 Autor

* **Alexandre de Souza Barbosa** — Módulo 03 / Unidade 09 (PRF 2025).
````[cite: 59, 64]
