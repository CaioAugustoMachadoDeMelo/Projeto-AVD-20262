# Credit Card Customers

O arquivo `BankChurners.csv` contém o dataset Credit Card Customers utilizado na Parte Específica.

- Origem: Kaggle — sakshigoyal7/credit-card-customers
- URL: https://www.kaggle.com/datasets/sakshigoyal7/credit-card-customers
- Arquivo original: 10.127 registros e 23 colunas
- Arquivo tratado: `BankChurners_tratado.csv`, 9.800 registros
- Tipo do problema: classificação e exploração da evasão de clientes
- Variáveis: quantitativas e qualitativas

O tratamento preserva o arquivo original e remove apenas registros com pelo menos dois valores
categóricos `Unknown`, além das duas colunas auxiliares de probabilidade fornecidas pelo dataset.
Os detalhes e justificativas estão no notebook `src/parte_especifica/eda.ipynb` e no relatório final.
