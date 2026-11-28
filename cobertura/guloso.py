"""Algoritmo guloso: rápido, mas pode não achar a melhor resposta. Custo: O(k · |M| · |R|)."""


def guloso(contagem, n_regioes, k):
    """Escolhe k regiões, uma por rodada, sempre a que mostra mais origens ainda não vistas.

    Devolve (regiões escolhidas, total de origens vistas após cada escolha).
    """
    restantes = dict(contagem)  # grupos de origens que nenhuma região escolhida viu ainda
    escolhidas, coberturas, total = [], [], 0

    for _ in range(k):
        # Para cada região, conta quantas origens novas ela traria
        ganho = [0] * n_regioes
        for mascara, qtd in restantes.items():
            m = mascara
            while m:  # passa por cada região em que esse grupo aparece
                bit = m & -m
                ganho[bit.bit_length() - 1] += qtd
                m ^= bit
        for j in escolhidas:
            ganho[j] = -1  # região já escolhida não entra de novo

        # Fica com a região que traz mais origens novas
        melhor = max(range(n_regioes), key=ganho.__getitem__)
        escolhidas.append(melhor)
        total += ganho[melhor]
        coberturas.append(total)

        # Tira da lista os grupos que essa região já mostrou, para não contar duas vezes
        restantes = {m: q for m, q in restantes.items() if not m >> melhor & 1}

    return escolhidas, coberturas
