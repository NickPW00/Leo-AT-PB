from bloom_filter import BloomFilter


class Sist_Vigilancia_Digital():
    def __init__(self, n, p):
        self.bf = BloomFilter.via_itens_probabilidade(n, p)
        self.consultas_feitas = []
        self.historico_preliminar = []
        self.quant_consultas = 0
        self.quant_verific_definitivas = 0
        self.quant_alarmes_falsos = 0


    def carregarRegistrosHistoricos(self, historico):
        self.bf.adicionarListaDeItens(historico)
        self.historico_preliminar = []
        return True


    def consultaIndividual(self, item):
        self.quant_consultas += 1
        resultado_preliminar = self.bf.contemItem(item)

        consulta_preliminar = "DEFINITIVAMENTE_DESCONHECIDO"
        consulta_banco = "DISPENSADO"

        if resultado_preliminar: # Só consulta banco se resultado preliminar vier True
            is_item_no_historico = item in self.historico_preliminar

            self.quant_verific_definitivas += 1
            consulta_preliminar = "POSSIVELMENTE_CONHECIDO"

            self.quant_alarmes_falsos += 0 if is_item_no_historico else 1
            consulta_banco = "ENCONTRADO" if is_item_no_historico else "NAO_ENCONTRADO"

        resultado_consulta = [item, consulta_preliminar, consulta_banco]
        self.consultas_feitas.append(resultado_consulta)
        return resultado_consulta


    def consultaEmLotes(self, itens):
        consulta_atual = []
        for i in itens:
            item = self.consultaIndividual(i)
            consulta_atual.append(item)

        return consulta_atual


