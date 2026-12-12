import random

QTD_HISTORICO = 2_000_000
QTD_CONHECIDOS = 250_000      # consultas que estão no histórico
QTD_DESCONHECIDOS = 250_000   # consultas que não estão no histórico
PREFIXOS = ["USR", "ADM", "SRV", "API"]

random.seed(42)

# Números distintos garantem IDs únicos
numeros = random.sample(range(16**8), QTD_HISTORICO + QTD_DESCONHECIDOS)
ids = [f"{random.choice(PREFIXOS)}-{n:08X}" for n in numeros]

historico = ids[:QTD_HISTORICO]
desconhecidos = ids[QTD_HISTORICO:]

consultas = random.sample(historico, QTD_CONHECIDOS) + desconhecidos
random.shuffle(consultas)

with open("historico.txt", "w", encoding="utf-8") as f:
    f.write("\n".join(historico) + "\n")

with open("consultas.txt", "w", encoding="utf-8") as f:
    f.write("\n".join(consultas) + "\n")

print(f"historico.txt: {len(historico)} IDs")
print(f"consultas.txt: {len(consultas)} IDs ({QTD_CONHECIDOS} conhecidos, {QTD_DESCONHECIDOS} desconhecidos)")