# Projeto AVD 2026.2

## EDA da parte comum

O notebook [`notebooks/parte_comum/eda.ipynb`](notebooks/parte_comum/eda.ipynb) contém o código do EDA do **Wine Quality RED**, com resultados de execução salvos. O dataset de vinhos tintos foi adotado para esta implementação, entre as opções permitidas pelo enunciado. A escolha deve ser mantida consistente nas próximas etapas da parte comum.

### Executar

Requer **Python 3.11 ou superior**. Para executar somente este notebook, as bibliotecas de análise são pandas, numpy, matplotlib e seaborn; o Jupyter fornece a interface.

Na raiz do repositório, usando o ambiente Python do projeto:

```bash
python -m pip install pandas numpy matplotlib seaborn notebook
python -m notebook notebooks/parte_comum/eda.ipynb
```

No Jupyter, reinicie o kernel e execute todas as células em ordem. No VS Code, abra o mesmo arquivo, selecione o interpretador com essas dependências e use **Run All**. O CSV está incluído no repositório; a execução da análise não exige download dos dados.

O `requirements.txt` da raiz reúne as dependências já existentes do projeto. O comando acima é a instalação mínima para executar somente o EDA comum, acrescentando a interface Jupyter Notebook. As versões efetivamente utilizadas na execução salva constam de [`out/parte_comum/metadados_execucao.json`](out/parte_comum/metadados_execucao.json).

### Conteúdo

| Pilar | Implementação |
|---|---|
| Estrutural | Dimensões, dicionário, tipos, ausentes, infinitos, repetições e verificações delimitadas de consistência |
| Distribucional | Estatísticas e histogramas das 11 medidas; frequências e barras da classe ordinal `quality` |
| Relacional | Pearson e Spearman nas 12 colunas, 66 pares únicos, relações dos 11 atributos com a classe e estatísticas por nota |
| Outliers | IQR de 1,5 nas 11 medidas, limites, contagens, registros rastreáveis e contagens por classe |

As tabelas CSV, quatro imagens PNG e os metadados de execução ficam em [`out/parte_comum/`](out/parte_comum/). Os resultados numéricos são exportados sem o arredondamento usado na exibição. Os nomes das colunas e os valores originais são preservados. `linha_csv` aponta para a posição no CSV original, incluindo o cabeçalho na linha 1.

Este notebook implementa somente o EDA comum. A padronização para agrupamento, o K-Means e as métricas são etapas separadas.

### Dados e referências

- [Dataset e proveniência](data/parte_comum/README.md).
- [Wine Quality - UCI Machine Learning Repository](https://archive.ics.uci.edu/dataset/186/wine+quality).
- Cortez, P.; Cerdeira, A.; Almeida, F.; Matos, T.; Reis, J. (2009). *Wine Quality [Dataset]*. [DOI: 10.24432/C56S3T](https://doi.org/10.24432/C56S3T).

## Parte específica

O notebook existente está em [`src/parte_especifica/eda.ipynb`](src/parte_especifica/eda.ipynb), com os arquivos de dados em `data/parte_especifica/`.
