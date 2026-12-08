
# Conversões
print(f"{13:08b}")
print(int("00001101", 2))

# Operacoes

a = 0b1100
b = 0b1010

print(f"{a & b : 04b}") 
print(f"{a | b : 04b}")
print(f"{a ^ b : 04b}")

# Nota - o :04b se refere a operação toda para transformar ela inteira em binario

def eh_impar(num):
    return (num & 0b0001) == 1

print(eh_impar(13))

def extrair_campo(x, inicio, largura):
    return (x >> inicio) & ((1 << largura) - 1)

print(f"{extrair_campo(0b10110110, 0, 3):08b}")

def ligar_bit(x, n):
    return x|(1 << n)

def desligar_bit(x, n):
    return x & ~(1<<n)

def inverter_bit(x, n):
    return x ^ (1<<n)

def testar_bit(x, n):
    return (x & (1<<n))!=0

def escrever_campo(x, inicio, largura, valor):
    mascara = ((1 << largura) - 1) << inicio
    x &= ~(mascara)
    valor = (valor & (1 << largura)-1) << inicio
    x |= valor
    return x
