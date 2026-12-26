# 📦 Atividade 04: Fechamento, Validação e Pacote Final Compactado — PRF 2025

![Módulo 03](https://img.shields.io/badge/M%C3%B3dulo-03-6C63FF?style=for-the-badge)
![Unidade 09](https://img.shields.io/badge/Unidade-09%20(AP4)-0078D4?style=for-the-badge)
![CRISP-DM](https://img.shields.io/badge/Metodologia-CRISP--DM-217346?style=for-the-badge)
![Status](https://img.shields.io/badge/Entrega-Projeto%20Final%20Compactado%20(.zip)-brightgreen?style=for-the-badge)

* **Módulo:** Módulo 03 — Unidade 09 (Projeto Prático Final · AP4)
* **Repositório consolidado:** `projeto_prf_2025_grupo01/`
* **Base de referência:** Datatran PRF 2025 (`72.529` acidentes; `5.210` fatais — taxa global de `7,18%`)
* **Entregas desta atividade:**
  * **Projeto Final Completo Compactado (`.zip`) — PRF 2025:** Pacote íntegro e reprodutível contendo todas as pastas e artefatos validados ao longo das fases do CRISP-DM.
  * **`M9_AP4_Guia_Fechamento_e_Apresentacao_PRF_2025.docx`:** Documento descritivo detalhando o cronograma de fechamento, o checklist final dos 12 itens do pacote compactado, os valores de referência para validação do Power BI, o roteiro completo da apresentação executiva (que será entregue na **Atividade 05**) e o preparo para perguntas da banca.

Esta atividade marca o **fechamento técnico e a empacotamento final** do projeto PRF 2025, assegurando que todos os códigos, bases, relatórios e visuais estejam consistentes entre si, prontos para submissão em formato `.zip` e alinhados ao roteiro da apresentação executiva da **Atividade 05**.

---

## ⏱️ 1. Cronograma de Fechamento (90 minutos)

| Tempo | Passo | Critério de Pronto |
| :---: | :--- | :--- |
| **0–15 min** | Organizar a pasta | Há uma única versão de cada arquivo na estrutura da Atividade 1 (`projeto_prf_2025_grupo01/`). |
| **15–30 min** | Executar script e SQL em pasta limpa | A saída mostra `72.529` acidentes, `5.210` fatais e `7,18%`, sem erro. |
| **30–40 min** | Validar o dashboard | Os valores batem exatamente com a tabela de referência (Seção 3). |
| **40–50 min** | Revisar README e relatório | Nenhum número do relatório difere do script ou do dashboard. |
| **50–80 min** | Revisar a apresentação e ensaiar duas vezes | A fala cabe em ~10 minutos e inclui as limitações metodológicas. |
| **80–90 min** | Compactar, testar e submeter | O arquivo compactado (`.zip`) abre em outro computador e passa no teste dos 10 minutos. |

---

## ✅ 2. Checklist Final do Pacote Compactado (12 Itens com Prova)

| Item | Como provar que está completo no pacote `.zip` |
| :--- | :--- |
| **Plano analítico inicial** | Traz pergunta central, público e matriz de perguntas (`01_plano_analitico/Planejamento_Estrategico_PRF_2025_Preenchido.docx`). |
| **Consultas SQL documentadas** | Executam do início ao fim no DuckDB, sem erro, e devolvem `5.210` fatais. |
| **Notebook Python** | *"Reiniciar e executar tudo"* termina sem erro. |
| **Base analítica completa** | `72.529` linhas; `acidente_fatal` presente; `km` sem nulos. |
| **Base modelável sem leakage** | Os testes da Atividade 2 passam (`auditoria_bases_prf_2025.py`). |
| **Árvore de decisão** | Imagem legível e parâmetros informados (`max_depth=4`, `balanced`, `random_state=42`). |
| **Regras com Lift e Cobertura** | 4 regras priorizadas (`R1` a `R4`), com interpretação gerencial e cautela (`07_arvore_regras/regras_priorizadas.xlsx`). |
| **Relatório exploratório e bivariado** | Todo percentual tem denominador (`05_eda/`). |
| **Dashboard Power BI** | Abre, atualiza e confere com os valores de referência da Seção 3. |
| **Relatório gerencial** | 5 a 8 páginas, com limitações declaradas (`08_relatorio/`). |
| **Apresentação executiva** | Segue a ordem *problema → dados → método → achados → recomendações → limites* (`09_apresentacao/` — entregue na **Atividade 05**). |
| **README do projeto** | Permite reproduzir o resultado sem perguntar nada ao grupo (raiz `/README.md`). |

---

## 🎯 3. Valores de Referência para Validação do Dashboard (Power BI)

| Filtro Aplicado | Acidentes | % Fatal | Também Conferir |
| :--- | :---: | :---: | :--- |
| **Sem filtro** | `72.529` | `7,18%` | `5.210` fatais; `6.043` mortos; `89.593` vítimas |
| **UF = MG** | `9.570` | `6,76%` | `647` fatais |
| **UF = MA** | `1.262` | `18,70%` | `236` fatais |
| **Tipo = Colisão frontal** | `4.739` | `29,46%` | `1.396` fatais |
| **Tipo = Atropelamento de pedestre** | `3.057` | `29,51%` | `902` fatais |
| **Fase do dia = Plena noite** | `24.781` | `10,18%` | `2.522` fatais |
| **Mês = maio** | `6.096` | `8,27%` | `504` fatais |

> **Dica de depuração:** Se algum total divergir, verifique filtros esquecidos na página, importação com tipo incorreto ou contagem de mortos no lugar de contagem de acidentes. Se `% fatal` resultar em `8,33%`, a medida está dividindo `mortos` (`6.043`) por `acidentes` (`72.529`).

---

## 🎤 4. Roteiro da Apresentação Final (Entrega da Atividade 05)

O documento anexo também define a estrutura dos **10 slides (~10 minutos)** que compõem a apresentação executiva a ser entregue na **Atividade 05**:

| # | Slide | Mensagem-Chave e Visual | Tempo |
| :---: | :--- | :--- | :---: |
| **1** | **Contexto e problema** | 1 em cada 14 acidentes registrados tem morte (`6.043` mortos em `72.529` acidentes). | `1 min` |
| **2** | **Dados utilizados** | Dados abertos da PRF — uma linha por acidente, ano completo de 2025, sem repetição. | `40 s` |
| **3** | **Metodologia CRISP-DM** | Seis fases, um artefato por fase, todos mapeados no README do pacote. | `40 s` |
| **4** | **Preparação e alvo** | Duas bases para dois usos, removendo todo *data leakage* (como `classificacao_acidente`). | `1 min` |
| **5** | **Indicadores principais** | `7,18%` como régua global de todas as comparações. | `40 s` |
| **6** | **Análise bivariada** | Os acidentes mais comuns não são os que mais matam (*Colisão traseira* `4,3%` vs. *Frontal* e *Atropelamento* `29,5%`). | `1 min 30 s` |
| **7** | **Dashboard** | Volume e proporção lado a lado — demonstração prática com MG vs. MA. | `1 min 30 s` |
| **8** | **Árvore explicável** | Combinações de fatores: `Colisão frontal` na raiz, seguida por atropelamento, trecho rural e período. | `1 min` |
| **9** | **Lift e Cobertura** | 4 regras priorizadas (`R1` a `R4`): `7,4%` dos acidentes e `36,7%` dos acidentes fatais. | `1 min` |
| **10** | **Recomendações e limitações** | Priorizar colisão frontal rural e atropelamento fora do pleno dia, ressaltando que os dados mostram **associação** (faltam fluxo e velocidade para falar em causa). | `1 min 30 s` |

---

## 💬 5. Preparo para Perguntas Prováveis da Banca

O guia registra respostas objetivas e metodologicamente rigorosas para seis questionamentos críticos:
* **Causalidade vs. associação ("A contramão causa a morte?"):** Os dados mostram associação (`46,6%` vs. `7,18%`); causalidade exigiria controlar velocidade, tipo de veículo e outros fatores.
* **Precisão de ~13% na árvore:** O modelo não se destina a prever casos individuais, mas a descrever grupos de risco cujas proporções se mantiveram estáveis no teste.
* **Exclusão de feridos da modelagem:** Só são conhecidos após o evento, junto com os mortos — configuraria vazamento de dados.
* **Maranhão como estado "mais perigoso":** Possui a maior proporção fatal entre os registrados; comparar perigo real exigiria dados de fluxo de veículos.
* **Piso de 1% de Cobertura:** Definido antes do ranking (≈ `725` acidentes) para evitar regras apoiadas em poucos casos.
* **Próximos passos com mais tempo:** Incorporar fluxo por trecho, comparar com 2024 e mapear os quilômetros com repetição das 4 situações críticas.

---

## 👤 Autor

* **Alexandre de Souza Barbosa** — Módulo 03 / Unidade 09 (PRF 2025).
````[cite: 64]
