"""Responde às perguntas do trabalho com os dados de maio/2023.

Uso: python -m cobertura.experimento dados
"""
import math
import sys
import time
from collections import Counter

from .dados import carregar
from .exato import exato
from .guloso import guloso
from .pd import otimo_por_k

K_EXATO = 6  # a força bruta só vai até 6 regiões; com 13 levaria uns 16 minutos


def main():
    regioes, contagem = carregar(sys.argv[1] if len(sys.argv) > 1 else "dados")
    n, total = len(regioes), sum(contagem.values())
    print(f"{total} origens em {len(contagem)} grupos, {n} regiões\n")

    # 1) Quantas e quais regiões bastam para 50%, 90% e 95% das origens
    ordem, coberturas = guloso(contagem, n, n)
    otimo = otimo_por_k(contagem, n)
    for pct in (50, 90, 95):
        k = next(k for k in range(1, n + 1) if otimo[k] >= pct * total / 100)
        print(f"{pct}% das origens: {k} regiões")
    print("primeiras escolhidas:", ", ".join(regioes[j] for j in ordem[:4]))

    # 2) O guloso acerta o ótimo? Quanto é mais rápido que a força bruta?
    acertos = sum(coberturas[k - 1] == otimo[k] for k in range(1, n + 1))
    print(f"\nguloso igual ao ótimo em {acertos} de {n} orçamentos")
    print(" k  combinações  cobertura  guloso(s)  exato(s)  aceleração")
    for k in range(1, K_EXATO + 1):
        inicio = time.perf_counter()
        guloso(contagem, n, k)
        t_guloso = time.perf_counter() - inicio

        inicio = time.perf_counter()
        _, cob_exato = exato(contagem, n, k)
        t_exato = time.perf_counter() - inicio

        print(f"{k:2d}  {math.comb(n, k):11d}  {100 * cob_exato / total:8.1f}%"
              f"  {t_guloso:9.3f}  {t_exato:8.3f}  {t_exato / t_guloso:9.1f}x")

    # 3) Quantas origens são locais e quantas aparecem em todas as regiões
    # (o número de bits ligados na sequência = em quantas regiões a origem apareceu)
    por_qtd = Counter()
    for mascara, qtd in contagem.items():
        por_qtd[bin(mascara).count("1")] += qtd
    print(f"\norigens em 1 região só: {100 * por_qtd[1] / total:.1f}%")
    print(f"origens em 2 regiões: {100 * por_qtd[2] / total:.1f}%")
    print(f"origens em todas as {n}: {100 * por_qtd[n] / total:.1f}%")


if __name__ == "__main__":
    main()
