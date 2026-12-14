# Operação Sentinela — Sistema de Vigilância Digital

Camada de verificação preliminar com **Filtro de Bloom** implementado do zero, seguida de verificação definitiva em **SQLite**.

- `DEFINITIVAMENTE_DESCONHECIDO` → dispensa a consulta ao banco.
- `POSSIVELMENTE_CONHECIDO` → consulta o SQLite (`ENCONTRADO` ou `NÃO_ENCONTRADO`).

## Estrutura

| Arquivo | Descrição |
|---|---|
| `bloom_filter.py` | Classe `BloomFilter` (bytearray + k hashes mmh3) |
| `sistema_avaliador.py` | Repositório SQLite e o sistema de verificação |
| `main.py` | Ponto de entrada (parâmetros via linha de comando) |
| `gerador_dados.py` | Gera `historico.txt` e `consultas.txt` |

## Requisitos

- Python 3.10+

```bash
pip install -r requirements.txt
```

## Como executar

**1. Gerar os dados de teste** (2.000.000 históricos e 500.000 consultas, metade conhecidas e metade desconhecidas):

```bash
python gerador_dados.py
```

**2. Rodar as configurações:**

```bash
python main.py --p 0.05     # Configuração A (5%)
python main.py --p 0.01     # Configuração B (1%)
python main.py --p 0.001    # Configuração C (0,1%)
```

**3. Teste de falso negativo (RF06)**, que consulta todo o histórico:

```bash
python main.py --teste
```

## Parâmetros

| Parâmetro | Padrão | Descrição |
|---|---|---|
| `--n` | `2000000` | Quantidade esperada de registros |
| `--p` | `0.01` | Taxa máxima de alarmes falsos |
| `--historico` | `historico.txt` | Arquivo com os identificadores históricos |
| `--consultas` | `consultas.txt` | Arquivo com os identificadores a consultar |
| `--saida` | `resultado.txt` | Arquivo de saída das classificações |
| `--banco` | `historico.db` | Arquivo do banco SQLite |
| `--teste` | — | Consulta o próprio histórico (teste do RF06) |

## Saída

- **Terminal:** relatório com m, k, memória, tempos, consultas dispensadas, verificações definitivas, alarmes falsos e taxa observada.
- **`resultado.txt`:** classificação e verificação definitiva de cada identificador:

```
USR-92AC110F
Classificação: POSSIVELMENTE_CONHECIDO
Verificação definitiva: ENCONTRADO
```
