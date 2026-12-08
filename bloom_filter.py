from math import ceil, log

from palavras import palavras_diferentes, palavras_inseridas

class BloomFilter():
    # m = número de bits no filtro / k = numero de hashes
    def __init__(self, m, k):
        self.tamanho_bits_m = m
        self.num_hashes_k = k
        self.bit_map = [False for _ in range(m)]

    @classmethod # n = numero de itens / p = possiblidade de falsos positivos
    def via_itens_probabilidade(cls, n, p):
        m = ceil((n * log(p)) / log(1 / pow(2, log(2))))
        k = max(round((m / n) * log(2)), 1)
        return cls(m, k)


    def _gerarPosicoes(self, item):
        posicoes_hasheadas = []
        for i in range(self.num_hashes_k):
            item_modificado = f"{item}{i}"
            item_hash = hash(item_modificado)
            posicao = item_hash % self.tamanho_bits_m
            posicoes_hasheadas.append(posicao)
        return posicoes_hasheadas


    def adicionarListaDeItens(self, itens):
        for item in itens:
            self.adicionarItem(item)


    def adicionarItem(self, item):
        posicoes = self._gerarPosicoes(item)
        for j in posicoes:
            self.bit_map[j] = True


    def contemItem(self, item):
        posicoes = self._gerarPosicoes(item)
        for j in posicoes:
            if self.bit_map[j] == False:
                return False
        return True
    

    def contemItensNaLista(self, itens):
        quant_conhecidos = 0
        quant_desconhecidos = 0
        itens_conhecidos = []
        itens_ignorados = []
        for i in itens:
            if self.contemItem(i):
                quant_conhecidos += 1
                itens_conhecidos.append(i)
            else:
                quant_desconhecidos += 1
                itens_ignorados.append(i)
        return quant_conhecidos, quant_desconhecidos, itens_conhecidos, itens_ignorados