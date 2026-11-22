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
