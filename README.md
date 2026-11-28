# Quantas regiões bastam em um cloud telescope de IBR?

Trabalho final de **INE410104 – Projeto e Análise de Algoritmos** (UFSC, 2026/2).

**Grupo:** Bruno Victor da Silva, Lucas Silvero Beiler e Bernardo Pasa Ribeiro.

Um *cloud telescope* captura a *Internet Background Radiation* (IBR) com sensores em várias regiões de nuvem, e cada sensor custa dinheiro. Tratamos a escolha das regiões como um problema de **máxima cobertura** (NP-difícil) e comparamos um algoritmo **guloso** com uma **busca exata** por força bruta.

## Resultados (maio/2023, 26 regiões da AWS)

| Pergunta | Resposta |
|---|---|
| Quantas regiões bastam para ver 50%, 90% e 95% das origens? | 4, 16 e 19 (as primeiras são Londres, Bahrein, Tóquio e Osaka) |
| O guloso acerta o ótimo? | Sim, em todos os orçamentos de 1 a 26 |
| Quanto o guloso é mais rápido? | ~400x com 6 regiões (0,05 s contra ~21 s) |
| Quantas origens são locais e quantas varrem tudo? | 56,7% aparecem em uma região só; 2,4% em todas as 26 |

## Código

| Arquivo | O que faz | Custo |
|---|---|---|
| `extracao/pcap_para_csv.py` | conta os pacotes de cada par (origem, sensor) | O(N) |
| `extracao/regioes_aws.py` | descobre a região de cada sensor pelo IP | |
| `cobertura/dados.py` | transforma cada origem em uma máscara de 26 bits e agrupa as iguais | |
| `cobertura/guloso.py` | algoritmo guloso | O(k · \|M\| · \|R\|) |
| `cobertura/exato.py` | força bruta | O(C(\|R\|, k) · \|M\|) |
| `cobertura/pd.py` | ótimo de todos os k, para conferir o guloso | O(2^\|R\| · \|R\|) |
| `cobertura/experimento.py` | roda tudo e imprime as respostas | |

\|R\| = regiões (26), \|M\| = grupos de origens (30.985), N = pacotes.

## Como rodar

Dataset: *Cloud Telescope Internet Background Radiation May 2023* (IEEE DataPort, doi:10.21227/sg9h-ta16), arquivo consolidado `.pcap.gz` (~924 MB). Os dados não vão para o repositório.

```sh
pip install -r requirements.txt
python extracao/pcap_para_csv.py ARQUIVO.pcap.gz dados/origem_sensor.csv
python extracao/regioes_aws.py ip-ranges.json dados/origem_sensor.csv dados/sensor_regiao.csv
python -m cobertura.experimento dados
```

O `ip-ranges.json` é a lista oficial de faixas de IP da AWS: https://ip-ranges.amazonaws.com/ip-ranges.json
