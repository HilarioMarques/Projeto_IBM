# Previsão de atrito de funcionários (IBM HR Analytics)

Projeto de classificação que estima o risco de um funcionário deixar a empresa. Inclui análise exploratória, comparação de modelos, interpretação dos coeficientes e um app em Streamlit.

## Base de dados

[IBM HR Analytics Employee Attrition & Performance](https://www.kaggle.com/datasets/pavansubhasht/ibm-hr-analytics-attrition-dataset/data), uma base **fictícia** disponível no Kaggle.

- 1.470 funcionários e 35 colunas, sem valores ausentes nem linhas duplicadas
- Classes desbalanceadas: 16,1% saíram da empresa
- Descrição das variáveis: [dicionário de dados](referencias/02_dicionario_de_dados.md)

## Método

1. **Análise exploratória:** remoção de colunas constantes e do identificador, distribuições e correlações.
2. **Pré-processamento:** one-hot, codificação ordinal e, conforme o modelo, `MinMaxScaler`, `StandardScaler` e `PowerTransformer`.
3. **Balanceamento:** `RandomUnderSampler` dentro do pipeline, aplicado só nos dados de treino de cada divisão.
4. **Validação:** validação cruzada estratificada com 5 divisões.
5. **Ajuste:** `GridSearchCV` na regressão logística, otimizando a precisão média (average precision).

## Resultados

### Comparação inicial (hiperparâmetros padrão)

| Modelo | ROC AUC | Precisão média | Recall | Precisão | F1 |
|---|---|---|---|---|---|
| SVC | 0,826 | 0,613 | 0,722 | 0,384 | 0,500 |
| Regressão logística | 0,816 | 0,590 | 0,738 | 0,357 | 0,481 |
| LightGBM | 0,791 | 0,482 | 0,704 | 0,332 | 0,451 |
| k-NN | 0,728 | 0,356 | 0,570 | 0,317 | 0,406 |
| Árvore de decisão | 0,656 | 0,236 | 0,629 | 0,276 | 0,383 |
| Dummy (referência) | 0,503 | 0,163 | 0,459 | 0,151 | 0,227 |

### Modelo final: regressão logística ajustada (L1, C = 1)

| ROC AUC | Precisão média | Recall | Precisão | F1 | Acurácia balanceada |
|---|---|---|---|---|---|
| 0,815 | 0,597 | 0,743 | 0,358 | 0,482 | 0,742 |

O modelo identifica cerca de 74% dos funcionários que saem. Em compensação, só cerca de 36% dos alertas se confirmam. O SVC teve resultado um pouco melhor na comparação inicial; a regressão logística permite interpretar os coeficientes.

## O que mais pesa na previsão

| Associado a **maior** risco | Associado a **menor** risco |
|---|---|
| Fazer hora extra | Maior envolvimento no trabalho |
| Ser solteiro | Cargo de diretor de pesquisa |
| Viajar a trabalho com frequência | Maior renda mensal |
| Cargo de representante de vendas ou técnico de laboratório | Departamento de P&D |

São associações aprendidas pelo modelo, não relações de causa.

## Como executar

```bash
git clone https://github.com/HilarioMarques/Projeto_IBM.git
cd Projeto_IBM

python -m venv .venv
source .venv/bin/activate
pip install pandas pyarrow scikit-learn==1.9.1 imbalanced-learn joblib streamlit matplotlib seaborn jupyter lightgbm xgboost

# gera dados/employee_attrition.parquet, usado pelo app
jupyter nbconvert --to notebook --execute notebooks/EDA.ipynb --output-dir /tmp

streamlit run home.py
```

## Estrutura

```
├── dados/          # base original (CSV)
├── modelos/        # modelo final (.joblib)
├── notebooks/      # EDA.ipynb, Modelos.ipynb e funções em src/
├── referencias/    # sobre a base e dicionário de dados
├── relatorios/     # imagens
└── home.py         # app Streamlit
```

## Limitações

- As métricas do modelo final vêm da mesma validação cruzada usada para escolher os hiperparâmetros; não há um conjunto de teste separado, então podem estar otimistas.
- Com a subamostragem, a probabilidade exibida pelo app não é calibrada e tende a superestimar o risco.
- O app fixa o estado civil como solteiro e usa a mediana para idade, nível do cargo e outras variáveis não perguntadas.
