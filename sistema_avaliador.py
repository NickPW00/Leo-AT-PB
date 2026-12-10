from bloom_filter import BloomFilter


class Sist_Vigilancia_Digital():
    def __init__(self, n, p):
        self.bf = BloomFilter.via_itens_probabilidade(n, p)
        self.historico_preliminar = []
        self.quant_consultas = 0
        self.quant_verific_definitivas = 0
        self.quant_alarmes_falsos = 0


    def carregarRegistrosHistoricos(self, caminho):
        with open(caminho, encoding="utf-8") as arquivo:
            for linha in arquivo:
                item = linha.strip()
                if item:
                    self.bf.adicionarItem(item)
                    # Adicionar depois também ao sqlite


    def consultaIndividual(self, item):
        self.quant_consultas += 1
        resultado_preliminar = self.bf.contemItem(item)

        consulta_preliminar = "DEFINITIVAMENTE_DESCONHECIDO"
        consulta_banco = "DISPENSADA"

        if resultado_preliminar: # Só consulta banco se resultado preliminar vier True
            is_item_no_historico = item in self.historico_preliminar

            self.quant_verific_definitivas += 1
            consulta_preliminar = "POSSIVELMENTE_CONHECIDO"

            self.quant_alarmes_falsos += 0 if is_item_no_historico else 1
            consulta_banco = "ENCONTRADO" if is_item_no_historico else "NAO_ENCONTRADO"

        resultado_consulta = [item, consulta_preliminar, consulta_banco]

        return resultado_consulta


    def consultaEmLotes(self, caminho_consultas, caminho_saida):
            with open(caminho_consultas, encoding="utf-8") as entrada, open(caminho_saida, "w", encoding="utf-8") as saida:
                for linha in entrada:
                    item = linha.strip()
                    if item:
                        item, preliminar, definitiva = self.consultaIndividual(item)
                        saida.write(f"{item}\nClassificação: {preliminar}\nVerificação definitiva: {definitiva}\n\n")
