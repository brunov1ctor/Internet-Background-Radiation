"""Força bruta: sempre acha a melhor resposta, mas fica lenta muito rápido. Custo: O(C(|R|, k) · |M|)."""
from itertools import combinations

import numpy as np


def exato(contagem, n_regioes, k):
    """Testa todas as combinações de k regiões e devolve (melhor combinação, origens vistas por ela)."""
    mascaras = np.array(list(contagem.keys()), dtype=np.int64) 
    qtds = np.array(list(contagem.values()), dtype=np.int64)

    melhor, melhor_cob = None, -1
    for comb in combinations(range(n_regioes), k):  # com 26 regiões e k = 6, são 230.230 combinações
        alvo = sum(1 << j for j in comb)  # a combinação também vira uma sequência de bits
        # Um grupo é visto se aparece em pelo menos uma região da combinação (algum bit em comum)
        cob = int(qtds[(mascaras & alvo) != 0].sum())
        if cob > melhor_cob:
            melhor, melhor_cob = list(comb), cob
    return melhor, melhor_cob
