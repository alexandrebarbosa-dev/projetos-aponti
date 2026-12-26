# Importação Validada da Base Analítica (Power BI) — PRF 2025

Esta fase do projeto **Acidentes nas Rodovias Federais do Brasil — 2025** documenta o carregamento inicial e a validação estrutural da base de dados tratada no **Power BI Desktop**, garantindo integridade de leitura, tipagem correta e consistência dos totais antes da criação das medidas DAX e dos visuais.

* **Objetivo:** Carregar a base tratada no Power BI com tipos e campos conferidos.
* **Produto esperado:** Base carregada sem erros de leitura e com totais básicos reconciliados com Python/SQL.
* **Arquivo do projeto:** `Projeto-PRF.pbix`

---

## 🛠️ Passo a Passo Executado

1. **Abertura do Power BI Desktop** e criação do arquivo de projeto do painel (`.pbix`).
2. **Importação do arquivo CSV tratado** contendo a base analítica completa dos registros da PRF 2025.
3. **Acesso ao Power Query** para inspeção da amostra de dados e conferência rigorosa dos **tipos de dados** (textos, inteiros, decimais, datas e indicador binário).
4. **Padronização de nomes de campos**, renomeando apenas quando estritamente necessário para facilitar a leitura no modelo.
5. **Limpeza estrutural**, removendo colunas claramente desnecessárias para o escopo analítico do dashboard.
6. **Carga no modelo de dados**, validando a ausência de erros de leitura ou linhas rejeitadas.

---

## ✅ Checklist de Validação (Reconciliação)

Para garantir que o modelo no Power BI reflete exatamente a base analisada em Python/SQL, os seguintes totais globais servem como parâmetro de conferência após a carga:

| Indicador de Controle | Valor Esperado (Baseline EDA) |
| :--- | :--- |
| **Total de registros (acidentes)** | `72.529` |
| **Total de acidentes fatais (`acidente_fatal = 1`)** | `5.210` |
| **Total de pessoas mortas (`mortos`)** | `6.043` |
| **Taxa global de acidentes fatais** | `7,18%` |
| **Total de feridos** | `83.550` (sendo `20.018` graves) |
| **Total de ilesos** | `76.406` |
| **Total de veículos envolvidos** | `144.922` |
| **Total de pessoas envolvidas** | `188.346`[cite: 1] |

---

## 🗂️ Principais Campos e Tipagem Conferida

| Categoria | Campos | Tipo Esperado no Power Query |
| :--- | :--- | :--- |
| **Variável-alvo** | `acidente_fatal` | Número inteiro (`0` ou `1`) |
| **Vítimas e envolvidos** | `pessoas`, `mortos`, `feridos`, `feridos_leves`, `feridos_graves`, `ilesos`, `veiculos` | Número inteiro |
| **Localização** | `uf`, `regiao`, `br` | Texto (ou inteiro para `br`) |
| **Referência da via** | `km` | Número decimal |
| **Dimensão temporal** | `mes`, `dia_semana`, `hora`, `fase_dia` | Texto / Número inteiro (conforme o recorte) |
| **Dinâmica e contexto** | `tipo_acidente`, `causa_acidente`, `condicao_metereologica`, `uso_solo`, `tipo_pista`, `sentido_via`, `tracado_via` | Texto[cite: 4, 5] |

> **Observação:** Valores categóricos ausentes foram previamente padronizados como `"Ignorado"` no tratamento da base para preservar os registros na análise[cite: 1].

---

## 📦 Artefato desta Fase

* Arquivo `.pbix` do Power BI Desktop contendo a base importada, limpa e validada, pronto para receber a modelagem de medidas DAX e a construção das páginas do dashboard.
