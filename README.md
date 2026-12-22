# Classificação de Fraudes em Transações Bancárias

Identify unusual bank transactions with a depth-limited decision tree.

## Run locally

Use Python 3.12 in a virtual environment.

```sh
python -m pip install -r requirements.txt
python analyze.py
python analyze.py path/to/data.csv
```

The default run uses a reproducible demo dataset. Pass a CSV to replace it. Required target column(s) fraud. All remaining columns become predictors. Demo features include amount distance frequency.

Results are written to `output/`. Synthetic examples illustrate the technique only. Do not use demo results to make real-world decisions.

## Project structure

Label validation lives in `analysis/domain.py`. The workflow accepts a data source, a training function and a reporting adapter. The CLI connects them and accepts an optional --output directory.

## Verification

Run `python -m unittest discover -s tests` and `python analyze.py` from the repository root.

<!-- fluxo -->
## Análise com dados de demonstração

A árvore usa valor, distância e frequência para classificar transações. Compare os dois tipos de erro fora da diagonal para distinguir alertas indevidos de ocorrências não detectadas.

Execute `python analyze.py` sem argumentos para usar a amostra incluída ou gerada pelo projeto. A execução produz `output/evaluation.png` e grava o resumo em `output/summary.csv`.

**1. Classificação das transações de teste**

![Classificação das transações de teste](docs/fluxo/1.png)
<!-- /fluxo -->
