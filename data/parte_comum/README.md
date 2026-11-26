# Wine Quality RED

Arquivo original de **vinhos tintos** do Wine Quality, UCI Machine Learning Repository. O arquivo de vinhos brancos não integra este recorte.

## Origem

- Página: https://archive.ics.uci.edu/dataset/186/wine+quality
- CSV: https://archive.ics.uci.edu/ml/machine-learning-databases/wine-quality/winequality-red.csv
- Metadados: https://archive.ics.uci.edu/ml/machine-learning-databases/wine-quality/winequality.names
- Download realizado em 26/11/2026.
- Licença informada pela UCI: [Creative Commons Attribution 4.0 International (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/).

## Arquivos preservados

| Arquivo | Tamanho | SHA-256 |
|---|---:|---|
| `winequality-red.csv` | 84.199 bytes | `4a402cf041b025d4566d954c3b9ba8635a3a8a01e039005d97d6a710278cf05e` |
| `winequality.names` | 3.305 bytes | `15d215e73b39105952380fd487e4ce1bf5a6b83a425abb285c2ec55193d3ca92` |

Os dois arquivos foram preservados conforme o download, sem alterações de conteúdo. O CSV utiliza ponto e vírgula como separador e ponto como separador decimal.

## Estrutura

O CSV contém 1.599 registros e 12 colunas: 11 medidas físico-químicas e `quality`. A fonte define `quality` como uma nota sensorial de 0 a 10. No arquivo de vinhos tintos, as notas observadas são 3, 4, 5, 6, 7 e 8.

As unidades das medidas não estão especificadas no arquivo `winequality.names`; o notebook utiliza os nomes e as escalas do CSV original. As saídas derivadas ficam em `out/parte_comum/`, separadas destes arquivos de origem.

## Referência

Cortez, P.; Cerdeira, A.; Almeida, F.; Matos, T.; Reis, J. (2009). **Wine Quality [Dataset]**. UCI Machine Learning Repository. https://doi.org/10.24432/C56S3T.

Artigo indicado nos metadados: Cortez et al. (2009). *Modeling wine preferences by data mining from physicochemical properties*. Decision Support Systems, 47(4), 547-553. https://doi.org/10.1016/j.dss.2009.05.016.
