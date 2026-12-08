# Criacao do Bloom Filter
from bloom_filter import BloomFilter
from palavras import palavras_inseridas, palavras_diferentes


bf = BloomFilter(1000, 7)
bf2 = BloomFilter.via_itens_probabilidade(100, 0.005)

# Adicioando Base
bf.adicionarListaDeItens(palavras_inseridas)
bf2.adicionarListaDeItens(palavras_inseridas)

# Verificando se ha falso negativo (Nao pode haver)
for i in palavras_inseridas:
    if bf.contemItem(i) == False:
        print("i")
    if bf2.contemItem(i) == False:
        print("i2")


resultados1 = bf.contemItensNaLista(palavras_diferentes)
resultados2 = bf2.contemItensNaLista(palavras_diferentes)
print(resultados1[0], resultados1[1], resultados1[2])
print(resultados2[0], resultados2[1], resultados2[2])

