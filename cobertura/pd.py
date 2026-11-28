"""Calcula a melhor resposta possível para todos os orçamentos (1 a 26 regiões).

Serve só para conferir se o guloso acertou. Custo: O(2^|R| · |R|).
Com 26 regiões são cerca de 67 milhões de combinações, e leva uns 3 segundos.
"""
import numpy as np


def otimo_por_k(contagem, n_regioes):
    """Devolve uma lista em que a posição k tem o máximo de origens que k regiões conseguem ver."""
    # Cada conjunto de regiões é um número de 26 bits (bit ligado = região dentro do conjunto).
    # escondidas[S] = quantas origens aparecem SÓ em regiões de S, ou seja,
    # quantas origens ficariam invisíveis se desligássemos todas as regiões de S.
    escondidas = np.zeros(1 << n_regioes, dtype=np.int32)
    for mascara, qtd in contagem.items():
        escondidas[mascara] = qtd

    # Um grupo que só aparece em {A, B} também fica escondido em {A, B, C}, {A, B, D}...
    # Este laço repassa a contagem de cada conjunto para todos os conjuntos maiores que o contêm,
    # tratando uma região (um bit) por vez.
    for b in range(n_regioes):
        blocos = escondidas.reshape(-1, 2, 1 << b)
        blocos[:, 1, :] += blocos[:, 0, :]

    # Quantas regiões tem cada conjunto (quantos bits ligados)
    tamanho = np.zeros(1 << n_regioes, dtype=np.uint8)
    for b in range(n_regioes):
        tamanho[1 << b: 1 << (b + 1)] = tamanho[:1 << b] + 1

    # Manter k regiões é o mesmo que desligar as outras n-k.
    # A melhor escolha é desligar o conjunto de n-k regiões que esconde menos origens.
    total = sum(contagem.values())
    otimo = [0] * (n_regioes + 1)
    for k in range(1, n_regioes + 1):
        desligadas = tamanho == n_regioes - k
        otimo[k] = total - int(escondidas[desligadas].min())
    return otimo
