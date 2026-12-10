# Criacao do Bloom Filter
import argparse
from sistema_avaliador import Sist_Vigilancia_Digital

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("-n", "--capacidade", type=int, default=2_000_000)
    parser.add_argument("-p", "--taxa-fp", type=float, default=0.01)
    parser.add_argument("--historico", default="historico.txt")
    parser.add_argument("--consultas", default="consultas.txt")
    parser.add_argument("--saida", default="resultado.txt")
    # parser.add_argument("--banco", default="historico.db")
    args = parser.parse_args()

    sistema = Sist_Vigilancia_Digital(args.n, args.p)

    sistema.carregarRegistrosHistoricos(args.historico)
    sistema.consultaEmLotes(args.consultas, args.saida)

