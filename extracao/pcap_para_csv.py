"""Conta quantos pacotes cada origem enviou a cada sensor.

Uso: python extracao/pcap_para_csv.py ARQUIVO.pcap.gz dados/origem_sensor.csv
"""
import csv
import gzip
import struct
import sys
from collections import Counter


def pacotes(caminho):
    """Lê o arquivo PCAPNG bloco a bloco e devolve os bytes de cada pacote."""
    with gzip.open(caminho, "rb") as f:
        while True:
            cabecalho = f.read(8)
            if len(cabecalho) < 8:
                return
            tipo, tamanho = struct.unpack("<II", cabecalho)
            corpo = f.read(tamanho - 8)
            if tipo == 6:  # bloco com um pacote capturado
                capturado = struct.unpack_from("<I", corpo, 12)[0]
                yield corpo[20:20 + capturado]


def main():
    entrada, saida = sys.argv[1], sys.argv[2]

    # Lê cada pacote uma única vez (21,8 milhões de pacotes): O(N)
    contagem = Counter()
    for pkt in pacotes(entrada):
        if len(pkt) < 34 or pkt[12:14] != b"\x08\x00":  # ignora o que não é IPv4
            continue
        # Quem enviou (origem) e qual sensor recebeu (IP de destino), em posições fixas do pacote
        origem, sensor = pkt[26:30], pkt[30:34]
        contagem[(origem, sensor)] += 1

    with open(saida, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["origem", "sensor", "pacotes"])
        for (origem, sensor), n in contagem.items():
            w.writerow([".".join(map(str, origem)), ".".join(map(str, sensor)), n])
    print(f"{len(contagem):,} pares origem-sensor salvos em {saida}")


if __name__ == "__main__":
    main()
