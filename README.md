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

## Rodando com Docker

Pré-requisitos: Docker Desktop aberto e o arquivo `data/churn.csv` no projeto.

### Build da imagem

```powershell
docker build -t churn:0.1 .
```

### Treino no container

```powershell
docker run --rm -v "${PWD}\data:/app/data" -v "${PWD}\artifacts:/app/artifacts" churn:0.1
```

- `data/` é montada no container, então o dado não fica dentro da imagem.
- O modelo treinado é gravado em `artifacts/churn_model.pkl`.
- Resultado esperado no teste: accuracy `0.7603634298693924` e ROC AUC `0.8059220770826356`.

Os comandos acima são para PowerShell. Em bash, troque `"${PWD}\data"` por `"$(pwd)/data"`, e faça o mesmo com `artifacts`.