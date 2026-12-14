# Criacao do Bloom Filter
import argparse
from Sist_Vigi_Digital.sistema_avaliador import Sist_Vigilancia_Digital

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--n", type=int, default=2_000_000)
    parser.add_argument("--p", type=float, default=0.01)
    parser.add_argument("--teste", type=bool, default=False)
    parser.add_argument("--historico", default="historico.txt")
    parser.add_argument("--consultas", default="consultas.txt")
    parser.add_argument("--saida", default="resultado.txt")
    parser.add_argument("--banco", default="historico.db")
    args = parser.parse_args()

    sistema = Sist_Vigilancia_Digital(args.n, args.p, args.banco)
    sistema.carregarRegistrosHistoricos(args.historico)
<<<<<<< HEAD

    if args.teste:
        sistema.consultaEmLotes(args.historico, "resultado_teste.txt")
    else:
        sistema.consultaEmLotes(args.consultas, args.saida)

    sistema.medicao_desempenho()
    sistema.repo.fechar()
=======
>>>>>>> 14b77dd421a6ce51b6f1e078bf6ca1510778d724

    if args.teste:
        sistema.consultaEmLotes(args.historico, "resultado_teste.txt")
    else:
        sistema.consultaEmLotes(args.consultas, args.saida)

    sistema.medicao_desempenho()
    sistema.repo.fechar()
