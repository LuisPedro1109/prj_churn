# prj_churn

Previsão de churn de clientes (classificação binária tabular) com Random Forest. O projeto é a refatoração do script `train_churn.py` em um pacote Python modular (`src/churn`), com configuração centralizada, dependências fixas e resultados reproduzíveis.

Autor: Luis Pedro

## Instalação

Requer Python 3.11 ou superior (testado com 3.13).

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -e .
```

No Linux ou Mac, a ativação é `source .venv/bin/activate`.

## Dados

O dataset não fica no Git. Coloque o arquivo em `data/churn.csv` antes de treinar. A coluna alvo é `Churn` e o identificador é `customerID`.

## Como rodar

```powershell
python -m churn.model
```

O comando treina o modelo, imprime as métricas no conjunto de teste (acurácia e ROC AUC) e salva o modelo em `artifacts/churn_model.pkl`.

## Estrutura

```
src/churn/
config.py # configurações (Pydantic)
data.py # carga e limpeza
features.py # transformações e encoder
model.py # treino
evaluate.py # métricas
```