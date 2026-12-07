from palavras import palavras_diferentes, palavras_inseridas

class BloomFilter():
    def __init__(self, m, k):
        self.tamanho_m = m
        self.num_hashes_k = k
        self.bit_map = [False for _ in range(m)]


    def _gerarPosicoes(self, item):
        posicoes_hasheadas = []
        for i in range(self.num_hashes_k):
            item_modificado = f"{item}{i}"
            item_hash = hash(item_modificado)
            posicao = item_hash % self.tamanho_m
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
        contador = 0
        itens_encontrados = []
        for i in itens:
            if self.contemItem(i):
                contador += 1
                itens_encontrados.append(i)
        return contador, itens_encontrados


# Criação do Bloom Filter
bf = BloomFilter(1000, 7)

# Adicioando Base
bf.adicionarListaDeItens(palavras_inseridas)

# Verificando se há falso negativo (Não pode haver)
for i in palavras_inseridas:
    if bf.contemItem(i) == False:
        print("i")


total, palavras = bf.contemItensNaLista(palavras_diferentes)
print(total)
print(palavras)




