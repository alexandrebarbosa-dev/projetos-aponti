# Medidas DAX Essenciais do Dashboard — PRF 2025

Esta fase do projeto **Acidentes nas Rodovias Federais do Brasil — 2025** documenta a criação e validação do conjunto mínimo de medidas em **DAX** dentro do modelo `Projeto-PRF.pbix` (tabela fato `fAcidentes`), garantindo que os principais indicadores respondam corretamente aos contextos de filtro do painel.

* **Objetivo:** Criar e validar os principais indicadores do painel.
* **Produto esperado:** Conjunto mínimo de medidas DAX funcionando e respondendo corretamente aos filtros.
* **Arquivo de referência:** `Medidas PRF - DAX.txt`
  
---

## 🛠️ Passo a Passo Executado

1. Criação da medida **`Total de Acidentes`** utilizando contagem distinta pelo identificador da ocorrência (`fAcidentes[id]`).
2. Criação de **`Total de Mortos`** (e consolidação dos demais totalizadores de vítimas, como feridos).
3. Criação de **`Total de Acidentes Fatais`** filtrando ocorrências com `fAcidentes[mortos] > 0`.
4. Criação da **`Taxa de Acidentes Fatais`** (percentual de ocorrências com pelo menos uma morte).
5. Criação dos indicadores complementares de letalidade: **`Mortos por 100 acidentes`** e **`Média de mortos por acidente fatal`**.
6. Inserção de **cartões** no relatório do Power BI para testar e reconciliar os resultados com a Análise Exploratória de Dados (EDA).

---

## 📐 Documentação das Medidas DAX

Abaixo estão as fórmulas exatamente como documentadas no arquivo `Medidas PRF - DAX.txt`:

```dax
// 1. Média de pessoas mortas considerando apenas acidentes fatais
Média de mortos por acidente fatal = 
CALCULATE(
    AVERAGE(fAcidentes[mortos]),
    fAcidentes[mortos] > 0
)

// 2. Relação de pessoas mortas por acidente registrado (multiplicar por 100 ou formatar como %/índice)
Mortos por 100 acidentes = 
DIVIDE([Total de mortos], [Total de acidentes], 0)

// 3. Proporção de acidentes fatais sobre o total de ocorrências (formatar como %)
Taxa de Acidentes Fatais = 
DIVIDE([Total de Acidentes Fatais], [Total de Acidentes], 0)

// 4. Contagem única de acidentes registrados na tabela fato
Total de Acidentes = 
DISTINCTCOUNT(fAcidentes[id])

// 5. Contagem de acidentes que registraram pelo menos uma morte
Total de Acidentes Fatais = 
CALCULATE([Total de acidentes], fAcidentes[mortos] > 0)

// 6. Soma total de vítimas fatais
Total de Mortos = 
SUM(fAcidentes[mortos])
