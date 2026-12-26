# 🛡️ Atividade 02: Auditoria das Bases e Verificação de Vazamento — PRF 2025

![Módulo 03](https://img.shields.io/badge/M%C3%B3dulo-03-6C63FF?style=for-the-badge)
![Unidade 09](https://img.shields.io/badge/Unidade-09%20(AP2)-0078D4?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge)
![Pandas](https://img.shields.io/badge/Pandas-150458?style=for-the-badge)
![Status](https://img.shields.io/badge/Status-Bases%20Aprovadas-brightgreen?style=for-the-badge)

* **Módulo:** Módulo 03 — Unidade 09 (Projeto Prático Final · AP2)
* **Repositório auditado:** `projeto_prf_2025_grupo01/`
* **Base de referência:** Datatran PRF 2025 (`72.529` registros; `5.210` fatais — taxa global de `7,18%`)
* **Entregáveis:**
  * `M9_AP2_Auditoria_das_Bases_PRF_2025.docx` — Quadro de verificação, lista de variáveis proibidas, prova empírica de vazamento e registro de decisões metodológicas.
  * `auditoria_bases_prf_2025.py` — Script Python de auditoria automatizada (`assert`).
  * Notebook de verificação (Colab) — Execução interativa das checagens de integridade e registro das decisões.

Esta atividade valida a integridade estrutural, a criação correta da variável-alvo (`acidente_fatal`) e a ausência total de vazamento de dados (*data leakage*) entre a **Base Analítica** e a **Base Modelável** do projeto PRF 2025.

---

## ✅ 1. Quadro de Verificação das Bases

| Verificação | Base Analítica (`base_analitica_prf_2025.csv`) | Base Modelável (`base_modelavel_prf_2025.csv`) | Situação |
| :--- | :--- | :--- | :---: |
| **Finalidade** | EDA, dashboard e relatório | Árvore de decisão | — |
| **Linhas** | `72.529` | `72.529` | **Aprovado** |
| **Colunas** | `39` (`30` originais + `9` criadas) | `14` (`13` explicativas + alvo) | **Aprovado** |
| **Ocorrências repetidas** | `0` IDs repetidos | Mesmas linhas, na mesma ordem | **Aprovado** |
| **Alvo: fatais / não fatais** | `5.210` / `67.319` | `5.210` / `67.319` | **Aprovado** |
| **Taxa global** | `7,18%` | `7,18%` | **Aprovado** |
| **Violações da regra do alvo** | `0` | `0` | **Aprovado** |
| `mortos`, `feridos`, `total_vitimas`, `indice_gravidade` | Presentes (necessárias) | Ausentes | **Aprovado** |
| `classificacao_acidente` e demais desfechos | Presentes | Ausentes | **Aprovado** |
| `km` após a conversão | Script M4: `26.675` nulos · Corrigido: `0` | Não se aplica | **Corrigido** |

---

## 🚫 2. Lista Completa de Variáveis Proibidas (*Data Leakage*)

Remover apenas as quatro variáveis básicas (`mortos`, `feridos`, `total_vitimas` e `indice_gravidade`) não é suficiente, pois mantém `classificacao_acidente` e outras variáveis de desfecho no modelo. Todas as **11 variáveis** abaixo foram excluídas da base modelável:

| Variável | Por que revela o desfecho |
| :--- | :--- |
| `mortos` | Define o próprio alvo (`acidente_fatal = 1` se `mortos >= 1`). |
| `feridos`, `total_vitimas`, `indice_gravidade` | São resultado do acidente; as duas últimas incluem os mortos no cálculo. |
| `feridos_leves`, `feridos_graves` | São as parcelas componentes de `feridos`. |
| `classificacao_acidente` | A categoria `'Com vítimas fatais'` equivale diretamente ao alvo. |
| `acidente_grave` | Vale `1` sempre que há morte. |
| `ilesos`, `ignorados`, `pessoas` | Contam o resultado de cada envolvido; junto com os feridos, permitem deduzir os mortos. |

---

## 🧪 3. Prova Empírica de Vazamento (Conjunto de Teste — 21.759 acidentes)

A mesma árvore de decisão (`max_depth=4`, `random_state=42`) foi treinada quatro vezes e avaliada no conjunto de teste. Um resultado perfeito (`AUC = 1,000`) comprova **vazamento de dados**, não sucesso preditivo:

| Variáveis Usadas | AUC | Recall (Fatais encontrados) | Precisão nos Fatais |
| :--- | :---: | :---: | :---: |
| **Base modelável correta (`13` explicativas)** | **`0,742`** | **`71,7%`** | **`13,4%`** |
| + `ilesos`, `ignorados` e `pessoas` | `0,768` | `70,4%` | `15,6%` |
| + `ilesos`, `ignorados`, `pessoas`, `feridos_leves` e `feridos_graves` | `0,885` | `87,8%` | `21,1%` |
| + `classificacao_acidente` | `1,000` | `100%` | `100%` |

---

## 📝 4. Decisões Metodológicas Registradas

| Decisão | Registro Metodológico |
| :--- | :--- |
| **Variáveis removidas por vazamento** | As 11 variáveis da lista completa de proibidas (`mortos`, `feridos`, `feridos_leves`, `feridos_graves`, `ilesos`, `ignorados`, `pessoas`, `total_vitimas`, `indice_gravidade`, `acidente_grave` e `classificacao_acidente`). |
| **`causa_acidente` mantida com cautela** | É registrada após a apuração da ocorrência e, em alguns casos, quase descreve o tipo de acidente. |
| **`municipio`, `id`, `km`, coordenadas e `veiculos` fora do modelo** | Nem todas são vazamento: há excesso de categorias (`municipio`), identificador sem valor analítico (`id`), localização específica demais (`km`/coordenadas) e decisão conservadora (`veiculos`). |
| **Diferença em relação ao Módulo 4** | A base do Módulo 4 possui 18 explicativas (também sem vazamento). O Módulo 7 reduziu para 13 ao remover redundâncias, simplificar o traçado (`tracado_principal`) e incluir `sentido_via`. |
| **Leitura do CSV (`decimal=","`)** | Obrigatório informar `decimal=","`. Sem isso, valores de `km` como `"546,2"` viram nulos (`26.675` nulos no script anterior vs. `0` após correção). |

---

## ⚙️ 5. Auditoria Automatizada (`auditoria_bases_prf_2025.py`)

O script `auditoria_bases_prf_2025.py` executa 4 travas automáticas (`assert`) garantindo a reprodutibilidade da auditoria:

1. **Contagem e unicidade:** Confirma `72.529` linhas nas duas bases e `id` único na base analítica.
2. **Integridade do alvo:** Verifica `((mortos >= 1) == (acidente_fatal == 1))` em 100% das linhas e exatamente `5.210` acidentes fatais em ambas as bases.
3. **Bloqueio de *data leakage*:** Garante interseção vazia entre o conjunto de 11 variáveis proibidas e as colunas de `base_modelavel_prf_2025.csv`.
4. **Conversão numérica:** Confirma `0` valores nulos na coluna `km` da base analítica.

### Como Executar

```bash
python auditoria_bases_prf_2025.py
```

**Saída esperada:**
```text
Bases aprovadas!
Base analítica: 72,529 linhas x 39 colunas
Base modelável: 72,529 linhas x 14 colunas
Alvo: 5,210 fatais (7.18%)
```

---

## 👤 Autor

* **Alexandre de Souza Barbosa** — Módulo 03 / Unidade 09 (PRF 2025).
````[cite: 60, 61, 62]
