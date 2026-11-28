"""Lê os CSVs gerados pela extração e agrupa as origens."""
import csv
from collections import Counter
from pathlib import Path


def carregar(pasta):
    """Devolve (nomes das regiões, contagem), em que contagem[máscara] = número de origens."""
    pasta = Path(pasta)
    with open(pasta / "sensor_regiao.csv", newline="", encoding="utf-8") as f:
        regiao_de = {linha["sensor"]: linha["regiao"] for linha in csv.DictReader(f)}
    regioes = sorted(set(regiao_de.values()))
    bit_de = {regiao: 1 << j for j, regiao in enumerate(regioes)}

    # Cada origem vira uma sequência de 26 bits, um por região: 1 = apareceu ali, 0 = não apareceu.
    # Ex.: 101 = vista nas regiões 0 e 2. Isso deixa as contas muito mais rápidas.
    mascara = {}
    with open(pasta / "origem_sensor.csv", newline="", encoding="utf-8") as f:
        for linha in csv.DictReader(f):
            ip = linha["origem"]
            mascara[ip] = mascara.get(ip, 0) | bit_de[regiao_de[linha["sensor"]]]

    # Origens com a mesma sequência se comportam igual, então viram um grupo só
    # e guardamos apenas quantas origens há em cada grupo (253.622 origens -> 30.985 grupos)
    return regioes, Counter(mascara.values())
