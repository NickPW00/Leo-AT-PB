from math import ceil, log
import mmh3

class BloomFilter():
    # m = número de bits no filtro / k = numero de hashes
    def __init__(self, m, k):
        self.tamanho_bits_m = m
        self.num_hashes_k = k
        self.bit_map = bytearray(((m+7)//8))

    @classmethod # n = numero de itens / p = possiblidade de falsos positivos
    def via_itens_probabilidade(cls, n, p):
        m = ceil((n * log(p)) / log(1 / pow(2, log(2))))
        k = max(round((m / n) * log(2)), 1)
        return cls(m, k)


    def _gerarPosicoes(self, item):
        item = str(item)
        posicoes_hasheadas = []
        for i in range(self.num_hashes_k):
            item_hash = mmh3.hash(item, seed=i)
            posicao = item_hash % self.tamanho_bits_m
            posicoes_hasheadas.append(posicao)
        return posicoes_hasheadas


    def adicionarListaDeItens(self, itens):
        for item in itens:
            self.adicionarItem(item)


    def adicionarItem(self, item):
        posicoes = self._gerarPosicoes(item)
        for j in posicoes:
            self.bit_map[j >> 3] |= 1 << (j & 7)


    def contemItem(self, item):
        posicoes = self._gerarPosicoes(item)
        for j in posicoes:
            if not bool(self.bit_map[j >> 3] & (1 << (j & 7))):
                return False
        return True