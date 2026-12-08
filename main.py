# Criacao do Bloom Filter
from bloom_filter import BloomFilter
from palavras import palavras_inseridas, palavras_diferentes


bf = BloomFilter(1000, 7)

# Adicioando Base
bf.adicionarListaDeItens(palavras_inseridas)

# Verificando se ha falso negativo (Nao pode haver)
for i in palavras_inseridas:
    if bf.contemItem(i) == False:
        print("i")


total, palavras = bf.contemItensNaLista(palavras_diferentes)
print(total)
print(palavras)
