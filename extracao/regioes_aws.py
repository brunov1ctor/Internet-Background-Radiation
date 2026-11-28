"""Descobre a região da AWS de cada sensor a partir do seu IP.

Lista oficial de faixas: https://ip-ranges.amazonaws.com/ip-ranges.json
Uso: python extracao/regioes_aws.py ip-ranges.json dados/origem_sensor.csv dados/sensor_regiao.csv
"""
import csv
import ipaddress
import json
import sys
from collections import Counter


def main():
    faixas_json, origem_sensor, saida = sys.argv[1:4]

    with open(faixas_json, encoding="utf-8") as f:
        faixas = json.load(f)["prefixes"]
    faixas.sort(key=lambda p: p["service"] != "EC2")  # em empate, vale a faixa de EC2
    redes = [(ipaddress.ip_network(p["ip_prefix"]), p["region"]) for p in faixas]

    # Pacotes recebidos por cada IP de sensor (112 IPs, pois algumas máquinas trocaram de IP)
    pacotes = Counter()
    with open(origem_sensor, newline="", encoding="utf-8") as f:
        for linha in csv.DictReader(f):
            pacotes[linha["sensor"]] += int(linha["pacotes"])

    with open(saida, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["sensor", "regiao", "pacotes"])
        for sensor, n in pacotes.most_common():
            ip = ipaddress.ip_address(sensor)
            # A faixa mais específica que contém o IP define a região
            dentro = [(rede.prefixlen, regiao) for rede, regiao in redes if ip in rede]
            regiao = max(dentro, key=lambda d: d[0])[1] if dentro else "desconhecida"
            w.writerow([sensor, regiao, n])
    print(f"{len(pacotes)} IPs de sensor salvos em {saida}")


if __name__ == "__main__":
    main()
